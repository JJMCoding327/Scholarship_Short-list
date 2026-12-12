# Scholarship_Short-list
simple python app that takes list of applicants, sorts them by highest score calculated with their GPA, Volunteer Hours, and Essay Score, and displays top applicant. I used merge sort as there is no worst-case pivot trap, and is pretty predictable.
# Demo
<img width="959" height="498" alt="Demo_Screenshot" src="https://github.com/user-attachments/assets/3d88cfad-bf37-4f42-ba1b-74bf32b5afd0" />

# Project Breakdown
<img width="431" height="232" alt="Project_Breakdown_FlowChart" src="https://github.com/user-attachments/assets/d82b4e4d-02f1-4042-a8e1-876ffe569f5c" />

# Steps to Run
1. Click on Render Link and wait for it to load
2. enter appropriate data into each input field on the left
3. press submit and the data will be shown on screen
4. do not use the same name as the last one, if you need to specify two people with the same first name, allow first initial of last name
5. put in appropriate numbers, no negatives for volunteer hours, GPA, and essay score, no GPA larger than 4, and Essay Score must be out of 10, with no bonus points.
6. when the app throws an error, put in the next answer and it will correct itself so you can see the rankings.
# Render Link
 https://scholarship-short-list.onrender.com
 # Author and Acknowledgements
 this program has been made by James MacInnes, and uses Artificial Intelligence to a) check for any built-in functions to turn two elements into ordered pairs (zip()), b) to find a Gradio function that throws an error without impacting the list (gr.error), c) how to display the score and name (gr.database) and finally, the one with the most AI usage, d) how to add sound to both a legal entry and an illegal entry (this took way too much time). Outside of these 4 uses, there is barely any AI usage.
