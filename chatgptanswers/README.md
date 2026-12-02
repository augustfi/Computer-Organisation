# ChatGPT explanations, cropped per exam item

Each `chatgptanswers/moduleN/<topic>/itemXY_....png` is the ChatGPT explanation for the exam
question with the **same file name** in `examquestions/moduleN/<topic>/`.

Per topic there are also two extra images:
- `00_overview_<source>.png`: the formula sheet / rules from the start of that ChatGPT PDF
- `99_summary_<source>.png`: the answer summary and cheat sheet from the end of it

| Topic | Source PDF | Items |
|---|---|---|
| module1/c_programming | DTEK_Q1_Pointer_Solutions_Illustrated.pdf | all 12 |
| module1/machine_code | RISC-V_All_15_Questions_Chat_Illustrated.pdf (Q3-Q15) | all 13 |
| module1/assembly | same PDF (Q1 = item 9b, Q2 = item 1a) | both |
| module2/timer | Q2_Clock_and_Timer_Exam_Preparation.pdf | all 8 |
| module5/cache_fields | cache_memory_chat_exact.pdf | all 14 |
| module5/cache_sim | Q5_Cache_Hit_Miss_Rate_Full_Chat.pdf | all 14 |
| module6/amdahl | Amdahls_Law_Original_Chat_Full.pdf | all 13 |
| module6/misc | Q6_Chat_Full_with_Figures.pdf (2018-06-05 Part B = 7b, Part C = 7c) | all 14 |

No ChatGPT answers yet: module2/io, all of module3, all of module4, module5/theory, part2.

`tools/crop_chatgpt_pdfs.py` rebuilds the crops (needs PyMuPDF and Pillow).
