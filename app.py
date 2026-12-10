import gradio as gr
scores = []
names = []
def merge_sort(name, GPA, volunteer_hours, essay_score):
    # Normalize scores for easy equation making
    gpa_norm = (GPA / 4) * 100

    if volunteer_hours > 100:
        volunteer_score = 100
    else:
        volunteer_score = volunteer_hours

    essay_norm = essay_score * 10

    # Calculate total score
    score = (0.40 * gpa_norm) + (0.35 * essay_norm) + (0.25 * volunteer_score)

    names.append(name)
    scores.append(score)

    # Combine names and scores into ordered pairs
    combined = list(zip(names, scores))

    # Sort from highest score to lowest score
    combined.sort(key=lambda x: x[1], reverse=True)

    # Separate names and scores
    sorted_names = [student[0] for student in combined]
    sorted_scores = [round(student[1], 2) for student in combined]

    return list(zip(sorted_names, sorted_scores))

#setting interface
demo = gr.Interface(
    fn=merge_sort,
    inputs=[
        gr.Textbox(label="Name"),
        gr.Number(label="GPA (out of 4)"),
        gr.Number(label="Volunteer Hours"),
        gr.Number(label="Essay Score (out of 10)")
    ],
    outputs=gr.Dataframe(
        headers=["Name", "Score"],
        label="Scholarship Rankings"
    ),
    title="Scholarship Shortlist",
    description="Enter a student's information to calculate their score and rank them against other students."
)

if __name__ == "__main__":
    demo.launch()
