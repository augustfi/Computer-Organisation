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
| module2/io | Q2_Complete_Exam_Preparation_Guide.pdf (sections 2.x, 3.x, 4.x) | all 20 |
| module3/combinational | Q3_Chat_Answers_With_All_Figures.pdf (1-11) | all 11 |
| module3/theory | same PDF (12 = 9c, 13 = 2c) | both |
| module3/arithmetic | same PDF (14-16) | all 3 |
| module3/sequential | Q3_memory_worked_solutions.pdf | all 9 |
| module3/register_file | register_file_all_12_solutions.pdf | all 12 |
| module4/hazards | Q4_Data_Hazards_Chat_Solutions.pdf | all 13 |
| module4/datapath | Q4_ALU_Processor_Design_All_14_Solutions.pdf (1-11) | all 11 |
| module4/alu | same PDF (12-14, plus the ALU function table as an overview) | all 3 |

No ChatGPT answers yet: module5/theory (items 1c, 6c, 6d) and part2.

Note: for the 2016-2018 I/O and hazards questions ChatGPT answered the original MIPS versions, while `examquestions/` shows the RISC-V versions for some of them (`RISCV_TRANSLATIONS.md`).

`tools/crop_chatgpt_pdfs.py` rebuilds the crops (needs PyMuPDF and Pillow).
