input gradio as gr
scores = []
names = []
def merge_sort(name, GPA, volunteer_hours, essay_score):
    gpa_norm = (GPA/4) x 100 #getting percentage
    if volunteer_hours > 100: #basic cap for volunteer hours, any more isn't really necessary
        volunteer_score = 100
    else:
        volunteer_score = volunteer_hours
    essay_norm = essay_score * 10 #essay is out of 10, so normalized to be out of 100
    score = (0.40*GPA) + (0.35 * essay_norm) + (0.3 * volunteer_score) #basic equation for the score.
    names.append(name)
    arr.append(score)
    # Base case: a list of 0 or 1 elements is already sorted
    if len(scores) <= 1:
        return arr

    # Divide the list into two halves
    mid = len(scores) // 2
    left_half = merge_sort(scores[:mid])
    right_half = merge_sort(scores[mid:])

    # Conquer: merge the sorted halves
    return merge(left_half, right_half)


def merge(left, right):
    sorted_list = []
    i = j = 0

    # Compare elements from both lists and append the smaller one
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            sorted_list.append(left[i])
            i += 1
        else:
            sorted_list.append(right[j])
            j += 1


    # Append any remaining elements from either list
    sorted_list.extend(left[i:])
    sorted_list.extend(right[j:])

    return sorted_list
demo = gr.Interface(
    fn= merge_sort,
    inputs= ["name", "GPA", "Volunteer Hours", "Essay Score"],
    outputs=["name rank", "scores"]
    title= Scholarship Shortlist,
    description="put in different names and their respective scores, and they will be given a ranking for who to pick first.",
)
if __name__ == "__main__":
    demo.launch()
