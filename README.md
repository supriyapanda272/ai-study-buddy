📚 AI Study Buddy

A beginner-friendly Python web application that helps students organize their study time, summarize notes, and practice Python through quizzes.

✨ Features

* 📅 Personalized Study Planner — Create a study schedule by entering a subject, daily study hours, number of days, and topics.
* 📝 Notes Summarizer — Generate a basic extractive summary from pasted notes.
* 📄 PDF Notes Support — Upload a PDF and extract its text for summarization.
* 🐍 Python Quiz — Answer multiple-choice questions, check correct answers, and view your score and percentage.
* 🌐 Interactive Web Interface — Use the application in your browser with Streamlit.

🛠️ Technologies Used

* Python
* Streamlit
* pypdf
* Visual Studio Code
* Git and GitHub

⚙️ Installation and Setup

1. Install Python 3 if it is not already installed.

2. Clone the repository

git clone YOUR_GITHUB_REPOSITORY_URL

Replace YOUR_GITHUB_REPOSITORY_URL with your actual repository URL.

3. Open the project folder

cd ai-study-buddy

4. Install the required libraries

python -m pip install streamlit pypdf

5. Run the web application

python -m streamlit run webapp.py

Open the local URL displayed in your terminal to use the application.

📌 Current Limitations

* The notes summarizer uses keyword frequency to select relevant sentences; it does not use an AI language model.
* Python quiz questions and answers are predefined.
* Study plans are generated using the user’s inputs and a simple topic rotation.
* Notes and quiz results are not permanently saved.

🚀 Future Improvements

* Integrate an AI language model for more meaningful summaries.
* Add more subjects and quiz questions.
* Save study plans, notes, and quiz results.
* Add progress tracking and downloadable study plans.
* Deploy the application online.

👩‍💻 Author

Created as a beginner Python project to practice programming and web application development.


## Screenshot

![AI Study Buddy Homepage](screenshots/home.png)