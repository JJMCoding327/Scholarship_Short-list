input gradio as gr

def merge_sort(arr):
    # Base case: a list of 0 or 1 elements is already sorted
    if len(arr) <= 1:
        return arr

    # Divide the list into two halves
    mid = len(arr) // 2
    left_half = merge_sort(arr[:mid])
    right_half = merge_sort(arr[mid:])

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
    fn = merge_sort,
    inputs = ["name and grade"],
    outputs = ["ranking"],
    api_name = ["Scholarship Shortlist"],
)
demo.launch(share = True)
