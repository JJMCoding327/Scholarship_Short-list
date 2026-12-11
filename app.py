import gradio as gr
import os
scores = [] #array for scores to be saved 
names = [] #arrays for names to be saved.

def merge_sort(combined): #merge sort algorithm called from later function calculate_score
    # Base case for first entry
    if len(combined) <= 1:
        return combined

    # Divide the list into two halves
    mid = len(combined) // 2
    left = merge_sort(combined[:mid])
    right = merge_sort(combined[mid:])

    # Merge the two sorted halves
    result = []
    i = 0
    j = 0

    while i < len(left) and j < len(right):
        # Sort from highest score to lowest score
        if left[i][1] >= right[j][1]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    # Add any remaining elements
    result.extend(left[i:])
    result.extend(right[j:])

    return result, gr.audio("C:\Users\jjame\Downloads\ding-bright-bell-whoosh-tomas-herudek-1-00-05.mp3")


def calculate_score(name, GPA, volunteer_hours, essay_score): #score calculation calling merge_sort
    #edge cases for each variable.
   # Check for blank or whitespace-only names
    if name is None or name.strip() == "":
        raise gr.Error("Please enter a valid student name."), gr.audio("C:\Users\jjame\Downloads\notification-negative-digital-chime-gfx-sounds-simple-notification-alert-3-0m01s.mp3")
        
    # Check if any number inputs were left completely blank (Gradio passes None)
    if GPA is None or volunteer_hours is None or essay_score is None:
        raise gr.Error("Please fill in all numerical fields before submitting."), gr.audio("C:\Users\jjame\Downloads\notification-negative-digital-chime-gfx-sounds-simple-notification-alert-3-0m01s.mp3")
        
    # Check for valid GPA (0.0 to 4.0)
    if GPA < 0 or GPA > 4:
        raise gr.Error("GPA must be between 0 and 4."), gr.audio("C:\Users\jjame\Downloads\notification-negative-digital-chime-gfx-sounds-simple-notification-alert-3-0m01s.mp3")
        
    # Check for negative volunteer hours
    if volunteer_hours < 0:
        raise gr.Error("Volunteer hours cannot be negative."), gr.audio("C:\Users\jjame\Downloads\notification-negative-digital-chime-gfx-sounds-simple-notification-alert-3-0m01s.mp3")
        
    #  Check for valid Essay Score bounds (0 to 10)
    if essay_score < 0 or essay_score > 10:
        raise gr.Error("Essay score must be between 0 and 10."), gr.audio("C:\Users\jjame\Downloads\notification-negative-digital-chime-gfx-sounds-simple-notification-alert-3-0m01s.mp3")
        
    # Prevent duplicate student names
    if name.strip().lower() in [n.lower() for n in names]:
        raise gr.Error(f"'{name.strip()}' is already on the shortlist."), gr.audio("C:\Users\jjame\Downloads\notification-negative-digital-chime-gfx-sounds-simple-notification-alert-3-0m01s.mp3")
        
    # Normalize scores for easy equation making
    gpa_norm = (GPA / 4) * 100

    if volunteer_hours > 100:
        volunteer_score = 100
    else:
        volunteer_score = volunteer_hours

    essay_norm = essay_score * 10

    # total score
    score = (0.40 * gpa_norm) + (0.35 * essay_norm) + (0.25 * volunteer_score)

    names.append(name)
    scores.append(score)

    # Combine names and scores into ordered pairs
    combined = list(zip(names, scores))

    # sort through merge_sort
    sorted_combined = merge_sort(combined)

    # Separate names and scores
    sorted_names = [student[0] for student in sorted_combined]
    sorted_scores = [round(student[1], 2) for student in sorted_combined]

    return list(zip(sorted_names, sorted_scores))


# Setting gradio interface
demo = gr.Interface(
    fn=calculate_score,
    inputs=[
        gr.Textbox(label="Name"),
        gr.Number(label="GPA (out of 4)"),
        gr.Number(label="Volunteer Hours"),
        gr.Number(label="Essay Score (out of 10)")
    ], #displaying score and name
    outputs=gr.Dataframe(
        headers=["Name", "Score"],
        label="Scholarship Rankings"
    ), 
    title="Scholarship Shortlist", #creating title of database.
    description="Enter a student's information to calculate their score and rank them against other students." #description
)

if __name__ == "__main__":
    demo.launch(
        server_name = "0.0.0.0",
        server_port = int(os.environ.get("PORT", 7860))
    )
