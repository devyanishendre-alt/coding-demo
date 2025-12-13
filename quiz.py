quiz = [
    {
        "question": "what is the capital of India?",
        "options" : ["A.Delhi" , "B.Mumbai" , "C.Kolkata" , "D.Chennai"],
        "answer" :"A"
    },
    {
       "question": "which language is primarily used for Data Science ?",
        "options" : ["A.C++" , "B.Python" , "C.Java" , "D.PHP"],
        "answer" :"B"
    },
    {
        "question": "who is the father of computer science?",
        "options" : ["A.ACharles Babbage" , "B. Alan Turing" , "C.Dennis Ritchie" , "D.Steve jobs"],
        "answer" :"A"
    },
    {  
        "question":"What is the output of this code print(type([1,2,3]))?",
        "options" :["A.<class'tuple'>" , "B.<class'list'>" , "C.<class'dic'>" , "D.<class'set'>"],
        "answer" :"B"
        
    },
    {
        "question":"What is the correct file extension for python files?",
        "options" :["A..pt" , "B..pyt" , "C..py" , "D..p"],
        "answer" :"C"
    },
    {
        "question":"Which of the following is not valid keyword in python?",
        "options" :["A.pass" , "B.eval" , "C.assert" , "D.nonlocal"],
        "answer" :"B"
    },
    {
        "question":"(x = python , print(x[2:5]))?",
        "options" :["A.tho" , "B.yth" , "C.hon" , "D.ytho"],
        "answer" :"A"
    },
    {
        "question":"which loop is guaranteed to execute at least once?",
        "options" :["A.for" , "B.while" , "C.do-while" , "D.None of these"],
        "answer" :"C"
    },
    {
        "question":"Which of the following is mutable?",
        "options" :["A.tuple" , "B.string" , "C.list" , "D.int"],
        "answer" :"C"
    },
    {
        "question":"How do you insert COMMENTS in python code?",
        "options" :["A.// this is the comment" , "B.# this is the comment" , "C./* this is the comment" , "D.--this is a comment"],
        "answer" :"B"
    }
]
score = 0
for i, q in enumerate(quiz,start=1):
    print(f"\nQuestion {i}:{q['question']}")
    for option in q["options"]:
        print(option)
    user_answer = input("Your answer (A/B/C/D): ").strip().upper()
    if user_answer==q["answer"]:
        print("correct!")
        score += 1
    else:
        print(f"wrong! correct answer is {q['answer']}")

print("\nQUIZE COMPLETE!")
print(f"your score: {score} out of {len(quiz)}")