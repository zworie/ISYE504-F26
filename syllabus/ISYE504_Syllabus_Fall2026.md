# ISYE 504: Operations Research Models for ISYE Applications

## Syllabus

*Public edition of the Fall 2026 syllabus, kept as an archive of the course as it ran. The teaching assistant's contact details have been removed. Logistics (Blackboard, dates, deadlines and the AMPL license) applied to enrolled students. This syllabus was prepared with the assistance of Claude (Anthropic); the instructor is responsible for all content and any errors.*

**Term:** Fall 2026

**Credit hours:** 3

**Delivery:** Online, asynchronous. There are no scheduled class meetings.

**Course site:** Blackboard.

**Instructor:**

  - **Name:** Dr. Ziteng Wang

  - **Office:** EB 240

  - **Email:** zwang3@niu.edu

  - **Phone:** (815) 753-9971

  - **Office hours:** Email is the fastest way to reach me, and I do my best to answer within one business day. I am also available to meet by appointment — email me and we will find a time.

**Course description:** (from NIU Graduate Catalog) A review of several operations research techniques such as linear programming, nonlinear programming, dynamic programming, goal programming, queuing theory, and Markov chains, and their applications to Industrial and Systems Engineering related problems.

**Fall 2026 course description:** This course provides a practical, application-oriented introduction to the models of operations research for engineers and managers. Core topics include linear programming, integer and network models, Bayesian modeling, Markov chains and Markov decision processes, and queuing theory, presented with an emphasis on problem formulation, interpretation, and computation. All computation is performed in Google Colab using Python and the AMPL modeling language, so that no software installation is required. Generative AI is integrated throughout as a technical co-pilot: students learn to direct it to draft models and code, and, just as deliberately, to audit its output for the errors it reliably produces. *The goal is to prepare working professionals who can recognize when an operations research model applies to a decision in their own organization, build and solve it, and defend the resulting recommendation to a non-technical decision-maker.*

**Prerequisites:**

(According to Catalog) None.

(Highly recommended) Basic knowledge of probability. Working knowledge of generative AI (such as ChatGPT, Claude, Gemini, etc.).

**Textbook:**

*No textbook is required.* All required material is provided in the weekly modules.

The following are useful optional references. None is required, and none needs to be purchased for this course.

  - Taha, H. A., *Operations Research: An Introduction*, 11th Edition, Pearson Education, 2023.

  - Rardin, R. L., *Optimization in Operations Research*, 2nd Edition, Pearson Education, 2016.

  - Hillier, F. S., and Lieberman, G. J., *Introduction to Operations Research*, 2024 release, McGraw Hill, 2024.

**Course objective:** To provide students with a working knowledge of the fundamental deterministic and probabilistic operations research models, practical skills for solving them computationally, and the judgment required to use and audit artificial intelligence tools in the process.

**Learning outcomes:**

Upon completion of this course, students will have the ability to:

1.  Recognize a decision problem in an engineering or business setting and identify it as an optimization, Bayesian, Markov, or queuing problem.

2.  Formulate that problem as a mathematical model, defining the decision variables, objective, and constraints in plain language before writing them in mathematical form, and stating the assumptions the model rests on.

3.  Solve the model computationally in Google Colab using Python and AMPL.

4.  Interpret the output, such as shadow prices, reduced costs, optimality gaps, posterior probabilities, steady-state probabilities, long-run costs, and queue metrics, as a business recommendation.

5.  Diagnose model failure, distinguishing among an infeasible model, an unbounded model, a model that solves but answers the wrong question, and a solver that has stalled.

6.  Direct artificial intelligence tools on modeling work and audit what they produce, including identifying models that are plausible but wrong.

7.  Communicate an operations research result to a non-technical decision-maker in one page.

**Relation to graduate program outcomes:**

This course contributes to the following outcomes of the graduate program:

1.  An ability to define and formulate Industrial and Systems Engineering problems.

2.  An ability to apply math and scientific tools to define, design, predict, improve, and optimize the system performance.

3.  An ability to independently learn advanced topics in Industrial and Systems Engineering.

4.  An ability to conduct research or project professionally and ethically.

5.  An ability to effectively communicate ideas/concepts and research findings through technical reports and professional presentations.

**Assignments and grading**

  - **Homework: 25%**
    
      - Homework must be completed individually.
    
      - No late homework will be accepted.

  - **Midterm exam: 25%**
    
      - Available Saturday, October 24, 9:00 am through Sunday, October 25, 11:59 pm.
    
      - Take-home and open-everything. Artificial intelligence tools are permitted, subject to the disclosure requirements below.

  - **Final exam: 25%**
    
      - Available Saturday, December 5, 9:00 am through Monday, December 7, 11:59 pm.
    
      - Take-home and open-everything. Artificial intelligence tools are permitted, subject to the disclosure requirements below.

  - **Course project: 25%**
    
      - Completed individually or in a team of two.
    
      - A list of case studies will be provided. Each case is labeled with the related topic, so that you can choose with full information. *Projects must come from this list.*
    
      - Deliverables: a report, a Google Colab notebook that runs from top to bottom without modification, and a recorded presentation aimed at a “manager”.
    
      - **Milestones:**
        
          - **Team formation email due Sunday, October 18, 11:59 pm.**
        
          - **Case selection email due Sunday, November 1, 11:59 pm.**
        
          - **Report, notebook, and recorded presentation due Friday, December 11, 11:59 pm.**

**Letter grades**

Each student will receive a letter grade based on their cumulative percentage score according to the following scales:

| **Grade** | **Range**  | **Grade** | **Range**  |
| --------- | ---------- | --------- | ---------- |
| A         | 94 – 100   | C+        | 64 – 69.99 |
| A-        | 88 – 93.99 | C         | 58 – 63.99 |
| B+        | 82 – 87.99 | C-        | 52 – 57.99 |
| B         | 76 – 81.99 | D         | 46 – 51.99 |
| B-        | 70 – 75.99 | F         | 0 – 45.99  |

**Exam policies:**

  - Students must complete the exams individually. Receiving help from others or giving help to others is strictly prohibited. No late work will be accepted.

  - Students must contact the instructor ahead of time if unable to take an exam within its specified time frame except for medical or other emergencies after which proper documentation will be required.

  - No make-up exams will be allowed without the instructor's approval.

  - The use of artificial intelligence tools on exams **is** permitted, and is governed by the AI policy below, including its disclosure requirements.

**Technology requirements:**

  - A computer with a web browser (such as Chrome) and a reliable internet connection.

  - A Google account, used to run Google Colab. *Nothing is installed on your computer.*

  - An AMPL license, provided at no cost by the instructor to enrolled students. (Public readers: see the repository README.)

  - Blackboard, for all course materials, announcements, and submissions.

**Tentative course schedule:**

| **Week** | **Dates**      | **Topics**                                            | **Due**                                              |
| -------- | -------------- | ----------------------------------------------------- | ---------------------------------------------------- |
| 1        | Aug 24 – 30    | Course overview. Introduction to Operations Research. |                                                      |
| 2        | Aug 31 – Sep 6 | Introduction to Linear Optimization models            |                                                      |
| 3        | Sep 7 – 13     | Solving linear optimization models                    |                                                      |
| 4        | Sep 14 – 20    | More linear optimization models                       |                                                      |
| 5        | Sep 21 – 27    | Integer optimization models.                          |                                                      |
| 6        | Sep 28 – Oct 4 | Solving integer models.                               |                                                      |
| 7        | Oct 5 – 11     | Introduction to network models                        |                                                      |
| 8        | Oct 12 – 18    | Solving network models. Midterm exam review.          |                                                      |
| 9        | Oct 19 – 25    | Midterm exam week. No lecture.                        | Midterm: Sat Oct 24 – Sun Oct 25                     |
| 10       | Oct 26 – Nov 1 | Bayesian modeling.                                    | Project case selection                               |
| 11       | Nov 2 – 8      | Markov chains.                                        |                                                      |
| 12       | Nov 9 – 15     | Markov decision processes.                            |                                                      |
| 13       | Nov 16 – 22    | Queuing systems                                       |                                                      |
| 14       | Nov 23 – 29    | Miscellaneous topics                                  |                                                      |
| 15       | Nov 30 – Dec 6 | Course review                                         | Final exam opens Sat Dec 5                           |
| —        | Dec 7 – 12     | Exam week                                             | Final exam closes Mon Dec 7 · Project due Fri Dec 11 |

**Policy on artificial intelligence and generative tools:**

1.  **Encouraged and integrated use.** In this course, students are permitted and encouraged to use Artificial Intelligence (AI) tools, including generative AI (e.g., ChatGPT, Gemini, Claude), AI coding assistants, and other automated systems. Learning to leverage AI effectively is an emerging and essential skill; therefore, you are expected to experiment with these tools to identify their benefits and limitations.

2.  **Student responsibility for content.** While AI is a powerful tool for augmenting human decision-making and brainstorming, it is not a replacement for your own critical thinking. You are fully responsible for any work you submit, including AI-generated content. You must verify all information to ensure it does not contain “hallucinations,” factual errors, biased information, or unethical content. You are required to thoroughly read and certify the accuracy and suitability of every submission.

3.  **Disclosure of usage.** To maintain academic transparency, you must disclose if you used AI in your work. Every assignment that utilizes AI must include a clear explanation of how the tool was used in your process (e.g., for brainstorming, drafting, debugging code, or refining style) and which specific platforms were employed. Failure to acknowledge the use of these tools may be considered a violation of academic honesty policies.

4.  **Scientific defense of work.** You must be prepared to explain and scientifically defend all aspects of your work product, including content originally generated by an AI. Because AI often lacks critical thinking and can produce inaccurate outputs, you must be able to argue a rationale for why the AI-generated portions of your assignment are appropriate, accurate, and scientifically sound.

5.  **Documentation and chat history requirements.** For any work involving chat-based AI tools (such as ChatGPT, Gemini, Claude, or Grok), you must provide a sharable link to the complete chat and prompt history. This documentation must:

  - Be referred to directly within your assignment.

  - Include the entire exchange and the specific input parameters/prompts used to guide the tool.

  - Remain accessible for the duration of the entire semester for instructor review.

**Academic integrity statement:** Good academic work must be based on honesty. The attempt of any student to present as his or her own work that which he or she has not produced is regarded by the faculty and administration as a serious offense. Students are considered to have cheated if they copy the work of another during an examination or turn in a paper or an assignment written, in whole or in part, by someone else. Students are guilty of plagiarism, intentional or not, if they copy material from books, magazines, or other sources without identifying and acknowledging those sources or if they paraphrase ideas from such sources without acknowledging them. Students guilty of, or assisting others in, either cheating or plagiarism on an assignment, quiz, or examination may receive a grade of F for the course involved and may be suspended or dismissed from the university.

**Americans with disabilities and non-discrimination statement:** If you need an accommodation for this class, please contact the Disability Resource Center as soon as possible. The DRC coordinates accommodations for students with disabilities. It is located in the Campus Life Building, Suite 180, and can be reached at 815-753-1303 or drc@niu.edu.

Also, please contact me privately as soon as possible so we can discuss your accommodations. Please note that you will not be required to disclose your disability, only your accommodations. The sooner you let me know your needs, the sooner I can assist you in achieving your learning goals in this course.

**Active-Duty Military and Veterans Statement.** If you are a veteran, on active duty, in the reserves, or a spouse or dependent, and an aspect of your present or prior service makes it difficult for you to fulfill the requirements of the course, keep me informed about your situation and I will work with you. For service members, should you receive military orders during the semester or know of classes that will be missed due to service commitments, please speak with your instructor as soon as possible to request accommodations. The Office of Military and Veteran Services serve as a central resource for our unique and diverse population of students at Northern Illinois University. By developing student-centered programming and providing excellent customer service, we strive to enhance the learning environment and develop a culture of inclusion for all military students. The Military and Veteran Services department can be reached at (815) 753-0691, mss@niu.edu, or Military and Veteran Services - NIU - Northern Illinois University.

**Syllabus change policy statement:** This syllabus is a guide and every attempt is made to provide an accurate overview of the course and its requirements. However, certain circumstances may make it necessary for me to modify the syllabus during the semester for your benefit and the changes may depend, in part, on course progress and our needs. I will announce any change to the syllabus as early as possible so that you can adjust your schedule. The department/ school will also be notified of any change.

**Mental health and well-being statement:** I understand that college students may experience a range of academic, social, and personal stressors, which can be overwhelming. You are not alone. Well-being at NIU offers resources, programs, and services. If you or someone you know need assistance with comprehensive or crisis mental health support, Counseling and Consultation Services (CCS) at 815-753-1206 is ready to help 24 hours a day, 7 days a week. Additionally, the National Suicide Prevention Lifeline can be reached at 988.
