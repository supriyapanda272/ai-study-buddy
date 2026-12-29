import streamlit as st

st.set_page_config(
    page_title="AI Study Buddy",
    page_icon="📚",
    layout="wide"
)

st.title("📚 AI Study Buddy")
st.write("Your personal AI-powered learning companion.")

st.divider()

st.subheader("What would you like to do today?")

feature = st.selectbox(
    "Choose a feature",
    [
        "Study Plan",
        "Notes Summarizer",
        "Python Quiz"
    ]
)

st.divider()

if feature == "Study Plan":
    st.header("📅 Create Your Study Plan")

    subject = st.text_input("Enter your subject")

    hours = st.number_input(
        "Daily study time (hours)",
        min_value=1,
        max_value=12,
        value=2
    )

    days = st.number_input(
        "How many days do you have?",
        min_value=1,
        max_value=30,
        value=7
    )

    topics = st.text_area(
        "Enter topics to study (optional)",
        placeholder="Example: Variables, Loops, Functions"
    )

    if st.button("Create Study Plan"):
        if subject.strip():
            st.success(f"Your personalized study plan for {subject}!")

            st.write(f"📚 **Subject:** {subject}")
            st.write(f"⏰ **Daily study time:** {hours} hours")
            st.write(f"📆 **Total duration:** {days} days")
            st.write(f"🕒 **Total study time:** {hours * days} hours")

            st.subheader("🗓️ Your Daily Schedule")

            for day in range(1, int(days) + 1):
                st.write(f"**Day {day}**")

                if topics.strip():
                    topic_list = [
                        topic.strip()
                        for topic in topics.split(",")
                        if topic.strip()
                    ]
                    topic = topic_list[(day - 1) % len(topic_list)]
                    st.write(f"📖 Study topic: {topic}")
                else:
                    st.write(f"📖 Study {subject} concepts")

                st.write(f"✍️ Practice and revision: {hours} hours total")

            st.info("Tip: Take short breaks and revise what you learned.")

        else:
            st.warning("Please enter a subject.")
            
elif feature == "Notes Summarizer":
    st.header("📝 Notes Summarizer")

    notes = st.text_area(
        "Paste your notes here",
        height=200
    )
    uploaded_pdf = st.file_uploader("Or upload your notes as a PDF", type=["pdf"])

    if uploaded_pdf:
      from pypdf import PdfReader
    reader = PdfReader(uploaded_pdf)
    pdf_text = "\n".join(
        page.extract_text() or "" for page in reader.pages
    )
    notes = pdf_text
    st.success("PDF uploaded successfully!")
    st.text_area("Extracted PDF text", notes, height=200)

    if st.button("Summarize Notes"):
      if notes.strip():
        import re

        text = re.sub(r"\s+", " ", notes).strip()
        sentences = re.split(r"(?<=[.!?])\s+", text)

        if len(sentences) <= 3:
            summary = text
        else:
            words = re.findall(r"\b[\w'-]+\b", text.lower())
            stop_words = {
                "the", "is", "a", "an", "and", "or", "to",
                "of", "in", "on", "for", "with", "this",
                "that", "are", "was", "it", "as", "by"
            }

            word_frequency = {}
            for word in words:
                if word not in stop_words:
                    word_frequency[word] = word_frequency.get(word, 0) + 1

            scored_sentences = []
            for index, sentence in enumerate(sentences):
                sentence_words = re.findall(
                    r"\b[\w'-]+\b", sentence.lower()
                )
                score = sum(
                    word_frequency.get(word, 0)
                    for word in sentence_words
                )
                scored_sentences.append((score, index, sentence))

            top_sentences = sorted(
                scored_sentences,
                key=lambda item: item[0],
                reverse=True
            )[:max(1, min(5, len(sentences) // 2))]

            top_sentences.sort(key=lambda item: item[1])
            summary = " ".join(item[2] for item in top_sentences)

        st.subheader("📝 Your Summary")
        st.write(summary)

    else:
        st.warning("Please paste your notes or upload a PDF first.")

elif feature == "Python Quiz":
    st.header("🐍 Python Quiz")

    questions = [
        {
            "question": "Which keyword defines a function in Python?",
            "options": ["func", "def", "function", "define"],
            "answer": "def"
        },
        {
            "question": "Which symbol is used for comments in Python?",
            "options": ["//", "#", "/*", "<!--"],
            "answer": "#"
        },
        {
            "question": "Which data type stores True or False?",
            "options": ["int", "str", "bool", "list"],
            "answer": "bool"
        },
        {
            "question": "Which function displays output in Python?",
            "options": ["input()", "print()", "show()", "display()"],
            "answer": "print()"
        },
        {
            "question": "Which brackets are used to create a Python list?",
            "options": ["()", "{}", "[]", "<>"],
            "answer": "[]"
        }
    ]

    with st.form("python_quiz"):
        answers = []

        for i, q in enumerate(questions):
            st.subheader(f"Question {i + 1}")
            selected = st.radio(
                q["question"],
                q["options"],
                key=f"quiz_{i}"
            )
            answers.append(selected)

        submitted = st.form_submit_button("Submit Quiz")

    if submitted:
        score = 0

        for i, q in enumerate(questions):
            if answers[i] == q["answer"]:
                score += 1
                st.success(f"Q{i + 1}: Correct!")
            else:
                st.error(
                    f"Q{i + 1}: Incorrect. "
                    f"Correct answer: {q['answer']}"
                )

        percentage = (score / len(questions)) * 100

        st.subheader("🏆 Quiz Result")
        st.write(f"**Your Score:** {score}/{len(questions)}")
        st.write(f"**Percentage:** {percentage:.0f}%")