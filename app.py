import gradio as gr
import os
import time
import shutil

scores = []
names = []

# Use relative paths (put success.mp3 and error.mp3 in the same folder as this script)
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
SUCCESS_SOUND = os.path.join(BASE_DIR, "success.mp3")
ERROR_SOUND = os.path.join(BASE_DIR, "error.mp3")

TEMP_DIR = os.path.join(BASE_DIR, "temp_audio")
os.makedirs(TEMP_DIR, exist_ok=True)


def get_fresh_audio(source_path):
    """Copies the sound to a uniquely named temp file so Gradio forces playback every time."""
    if not os.path.exists(source_path):
        print(f"AUDIO FILE NOT FOUND: {source_path}")
        return None
    
    # Clean up old temp files so disk space doesn't fill up
    for old_file in os.listdir(TEMP_DIR):
        try:
            os.remove(os.path.join(TEMP_DIR, old_file))
        except OSError:
            pass

    unique_path = os.path.join(TEMP_DIR, f"alert_{int(time.time() * 1000)}.mp3")
    shutil.copy(source_path, unique_path)
    return unique_path


def merge_sort(combined):
    if len(combined) <= 1:
        return combined

    mid = len(combined) // 2
    left = merge_sort(combined[:mid])
    right = merge_sort(combined[mid:])

    result = []
    i = 0
    j = 0

    while i < len(left) and j < len(right):
        if left[i][1] >= right[j][1]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])
    return result


def get_current_table():
    return list(zip(names, [round(s, 2) for s in scores]))


def calculate_score(name, GPA, volunteer_hours, essay_score):
    if name is None or name.strip() == "":
        gr.Warning("Please enter a valid student name.")
        return get_current_table(), get_fresh_audio(ERROR_SOUND)

    if GPA is None or volunteer_hours is None or essay_score is None:
        gr.Warning("Please fill in all numerical fields before submitting.")
        return get_current_table(), get_fresh_audio(ERROR_SOUND)

    if GPA < 0 or GPA > 4:
        gr.Warning("GPA must be between 0 and 4.")
        return get_current_table(), get_fresh_audio(ERROR_SOUND)

    if volunteer_hours < 0:
        gr.Warning("Volunteer hours cannot be negative.")
        return get_current_table(), get_fresh_audio(ERROR_SOUND)

    if essay_score < 0 or essay_score > 10:
        gr.Warning("Essay score must be between 0 and 10.")
        return get_current_table(), get_fresh_audio(ERROR_SOUND)

    clean_name = name.strip()
    if clean_name.lower() in [n.lower() for n in names]:
        gr.Warning(f"{clean_name} is already on the shortlist.")
        return get_current_table(), get_fresh_audio(ERROR_SOUND)

    gpa_norm = (GPA / 4) * 100
    volunteer_score = 100 if volunteer_hours > 100 else volunteer_hours
    essay_norm = essay_score * 10

    score = (0.40 * gpa_norm) + (0.35 * essay_norm) + (0.25 * volunteer_score)

    names.append(clean_name)
    scores.append(score)

    combined = list(zip(names, scores))
    sorted_combined = merge_sort(combined)

    names[:] = [student[0] for student in sorted_combined]
    scores[:] = [student[1] for student in sorted_combined]

    return get_current_table(), get_fresh_audio(SUCCESS_SOUND)


demo = gr.Interface(
    fn=calculate_score,
    inputs=[
        gr.Textbox(label="Name"),
        gr.Number(label="GPA (out of 4)"),
        gr.Number(label="Volunteer Hours"),
        gr.Number(label="Essay Score (out of 10)")
    ],
    outputs=[
        gr.Dataframe(headers=["Name", "Score"], label="Scholarship Rankings"),
        gr.Audio(label="Notification Sound", autoplay=True)
    ],
    title="Scholarship Shortlist",
    description="Enter a student's information to calculate their score and rank them against other students."
)

if __name__ == "__main__":
    # Let Gradio automatically pick up GRADIO_SERVER_PORT or PORT without crashing
    port = os.environ.get("PORT")
    demo.launch(
        server_name="0.0.0.0",
        server_port=int(port) if port else None,
        allowed_paths=[BASE_DIR, TEMP_DIR]
    )
