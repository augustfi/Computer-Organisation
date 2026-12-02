import re, sys, os
import pymupdf
from PIL import Image

UP = '/root/.claude/uploads/36e8004d-ad81-515b-b3eb-8051e3e15fa5/'
OUT = sys.argv[1]
ZOOM = 2.5

# (pdf, topic folder for overview/summary, [(heading prefix, output relpath or None)], terminal heading)
# Heading list is in document order. Each section runs to the next heading in the list.
SPECS = [
 ('e867a24d-DTEK_Q1_Pointer_Solutions_Illustrated.pdf', 'module1/c_programming', [
   ('1. 2019-01-12', 'module1/c_programming/item8b_2019-01-12_Q1b.png'),
   ('2. 2018-06-05', 'module1/c_programming/item7c_2018-06-05_Q1c.png'),
   ('3. 2018-06-05', 'module1/c_programming/item7b_2018-06-05_Q1b.png'),
   ('4. 2018-03-15', 'module1/c_programming/item6a_2018-03-15_Q1a.png'),
   ('5. 2018-01-15', 'module1/c_programming/item5a_2018-01-15_Q1a.png'),
   ('6. 2017-06-08', 'module1/c_programming/item4b_2017-06-08_Q1b.png'),
   ('7. 2017-03-16', 'module1/c_programming/item3a_2017-03-16_Q1a.png'),
   ('8. 2017-01-12', 'module1/c_programming/item2b_2017-01-12_Q1b.png'),
   ('9. 2020-06-05', 'module1/c_programming/item13a_2020-06-05_Q1a.png'),
   ('10. 2020-03-11', 'module1/c_programming/item12b_2020-03-11_Q1b.png'),
   ('11. 2020-01-13', 'module1/c_programming/item11a_2020-01-13_Q1a.png'),
   ('12. 2019-06-05', 'module1/c_programming/item10a_2019-06-05_Q1a.png'),
 ], 'All answers — quick revision sheet'),
 ('ae8dd906-RISC-V_All_15_Questions_Chat_Illustrated.pdf', 'module1/machine_code', [
   ('Question 1 –', 'module1/assembly/item9b_2019-03-13_Q1b.png'),
   ('Question 2 –', 'module1/assembly/item1a_2016-06-09_Q1a.png'),
   ('Question 3 –', 'module1/machine_code/item9a_2019-03-13_Q1a.png'),
   ('Question 4 –', 'module1/machine_code/item8a_2019-01-12_Q1a.png'),
   ('Question 5 –', 'module1/machine_code/item7a_2018-06-05_Q1a.png'),
   ('Question 6 –', 'module1/machine_code/item6b_2018-03-15_Q1b.png'),
   ('Question 7 –', 'module1/machine_code/item5b_2018-01-15_Q1b.png'),
   ('Question 8 –', 'module1/machine_code/item4a_2017-06-08_Q1a.png'),
   ('Question 9 –', 'module1/machine_code/item3b_2017-03-16_Q1b.png'),
   ('Question 10 –', 'module1/machine_code/item2a_2017-01-12_Q1a.png'),
   ('Question 11 –', 'module1/machine_code/item1b_2016-06-09_Q1b.png'),
   ('Question 12 –', 'module1/machine_code/item13b_2020-06-05_Q1b.png'),
   ('Question 13 –', 'module1/machine_code/item12a_2020-03-11_Q1a.png'),
   ('Question 14 –', 'module1/machine_code/item11b_2020-01-13_Q1b.png'),
   ('Question 15 –', 'module1/machine_code/item10b_2019-06-05_Q1b.png'),
 ], 'All final answers – RISC-V'),
 ('29a40b0a-Q2_Clock_and_Timer_Exam_Preparation.pdf', 'module2/timer', [
   ('Question 1 —', 'module2/timer/item1b_2016-06-09_Q2b.png'),
   ('Question 2 —', 'module2/timer/item3c_2017-03-16_Q2c.png'),
   ('Question 3 —', 'module2/timer/item6b_2018-03-15_Q2b.png'),
   ('Question 4 —', 'module2/timer/item8b_2019-01-12_Q2b.png'),
   ('Question 5 —', 'module2/timer/item9a_2019-03-13_Q2a.png'),
   ('Question 6 —', 'module2/timer/item11b_2020-01-13_Q2b.png'),
   ('Question 7 —', 'module2/timer/item12a_2020-03-11_Q2a.png'),
   ('Question 8 —', 'module2/timer/item13a_2020-06-05_Q2a.png'),
 ], '4. How to recognize which formula to use'),
 ('aeb2127b-cache_memory_chat_exact.pdf', 'module5/cache_fields', [
   ('Question 1 —', 'module5/cache_fields/item9a_2019-03-13_Q5a.png'),
   ('Question 2 —', 'module5/cache_fields/item8a_2019-01-12_Q5a.png'),
   ('Question 3 —', 'module5/cache_fields/item7a_2018-06-05_Q5a.png'),
   ('Question 4 —', 'module5/cache_fields/item6a_2018-03-15_Q5a.png'),
   ('Question 5 —', 'module5/cache_fields/item5a_2018-01-15_Q5a.png'),
   ('Question 6 —', 'module5/cache_fields/item4a_2017-06-08_Q5a.png'),
   ('Question 7 —', 'module5/cache_fields/item3b_2017-03-16_Q5b.png'),
   ('Question 8 —', 'module5/cache_fields/item3a_2017-03-16_Q5a.png'),
   ('Question 9 —', 'module5/cache_fields/item2a_2017-01-12_Q5a.png'),
   ('Question 10 —', 'module5/cache_fields/item1b_2016-06-09_Q5b.png'),
   ('Question 11 —', 'module5/cache_fields/item13a_2020-06-05_Q5a.png'),
   ('Question 12 —', 'module5/cache_fields/item12a_2020-03-11_Q5a.png'),
   ('Question 13 —', 'module5/cache_fields/item11a_2020-01-13_Q5a.png'),
   ('Question 14 —', 'module5/cache_fields/item10a_2019-06-05_Q5a.png'),
 ], '3. All final answers'),
 ('8f0ae470-Q5_Cache_Hit_Miss_Rate_Full_Chat.pdf', 'module5/cache_sim', [
   ('Question 1 —', 'module5/cache_sim/item9b_2019-03-13_Q5b.png'),
   ('Question 2 —', 'module5/cache_sim/item8b_2019-01-12_Q5b.png'),
   ('Question 3 —', 'module5/cache_sim/item7b_2018-06-05_Q5b.png'),
   ('Question 4 —', 'module5/cache_sim/item6b_2018-03-15_Q5b.png'),
   ('Question 5 —', 'module5/cache_sim/item5b_2018-01-15_Q5b.png'),
   ('Question 6 —', 'module5/cache_sim/item5c_2018-01-15_Q5c.png'),
   ('Question 7 —', 'module5/cache_sim/item4b_2017-06-08_Q5b.png'),
   ('Question 8 —', 'module5/cache_sim/item3c_2017-03-16_Q5c.png'),
   ('Question 9 —', 'module5/cache_sim/item2b_2017-01-12_Q5b.png'),
   ('Question 10 —', 'module5/cache_sim/item1a_2016-06-09_Q5a.png'),
   ('Question 11 —', 'module5/cache_sim/item13b_2020-06-05_Q5b.png'),
   ('Question 12 —', 'module5/cache_sim/item12b_2020-03-11_Q5b.png'),
   ('Question 13 —', 'module5/cache_sim/item11b_2020-01-13_Q5b.png'),
   ('Question 14 —', 'module5/cache_sim/item10b_2019-06-05_Q5b.png'),
 ], '3. Summary of all answers'),
 ('e10efbd4-Amdahls_Law_Original_Chat_Full.pdf', 'module6/amdahl', [
   ('Question 1 —', 'module6/amdahl/item1b_2016-06-09_Q6b.png'),
   ('Question 2 —', 'module6/amdahl/item2a_2017-01-12_Q6a.png'),
   ('Question 3 —', 'module6/amdahl/item3b_2017-03-16_Q6b.png'),
   ('Question 4 —', 'module6/amdahl/item4a_2017-06-08_Q6a.png'),
   ('Question 5 —', 'module6/amdahl/item5a_2018-01-15_Q6a.png'),
   ('Question 6 —', 'module6/amdahl/item6b_2018-03-15_Q6b.png'),
   ('Question 7 —', 'module6/amdahl/item7a_2018-06-05_Q6a.png'),
   ('Question 8 —', 'module6/amdahl/item8b_2019-01-12_Q6b.png'),
   ('Question 9 —', 'module6/amdahl/item9a_2019-03-13_Q6a.png'),
   ('Question 10 —', 'module6/amdahl/item10a_2019-06-05_Q6a.png'),
   ('Question 11 —', 'module6/amdahl/item11a_2020-01-13_Q6a.png'),
   ('Question 12 —', 'module6/amdahl/item12b_2020-03-11_Q6b.png'),
   ('Question 13 —', 'module6/amdahl/item13a_2020-06-05_Q6a.png'),
 ], '3. Summary of all answers'),
 ('943acddb-Q6_Chat_Full_with_Figures.pdf', 'module6/misc', [
   ('1. Exam 2016-06-09', 'module6/misc/item1a_2016-06-09_Q6a.png'),
   ('2. Exam 2017-01-12', 'module6/misc/item2b_2017-01-12_Q6b.png'),
   ('3. Exam 2017-03-16', 'module6/misc/item3a_2017-03-16_Q6a.png'),
   ('4. Exam 2017-06-08', 'module6/misc/item4b_2017-06-08_Q6b.png'),
   ('5. Exam 2018-01-15', 'module6/misc/item5b_2018-01-15_Q6b.png'),
   ('6. Exam 2018-03-15', 'module6/misc/item6a_2018-03-15_Q6a.png'),
   ('7. Exam 2018-06-05', 'module6/misc/item7b_2018-06-05_Q6b.png'),
   ('Part C – AVX calculation', 'module6/misc/item7c_2018-06-05_Q6c.png'),
   ('8. Exam 2019-01-12', 'module6/misc/item8a_2019-01-12_Q6a.png'),
   ('9. Exam 2019-03-13', 'module6/misc/item9b_2019-03-13_Q6b.png'),
   ('10. Exam 2019-06-05', 'module6/misc/item10b_2019-06-05_Q6b.png'),
   ('11. Exam 2020-01-13', 'module6/misc/item11b_2020-01-13_Q6b.png'),
   ('12. Exam 2020-03-11', 'module6/misc/item12a_2020-03-11_Q6a.png'),
   ('13. Exam 2020-06-05', 'module6/misc/item13b_2020-06-05_Q6b.png'),
 ], 'Complete revision cheat sheet'),
]


def lines(page):
    out = []
    for b in page.get_text('dict')['blocks']:
        for l in b.get('lines', []):
            t = ''.join(s['text'] for s in l['spans']).strip()
            if t:
                out.append((t, pymupdf.Rect(l['bbox'])))
    return out


def find(doc, prefix, start):
    """First line starting with prefix at or after position start=(page,y)."""
    for pi in range(start[0], len(doc)):
        cands = [(r.y0, t) for t, r in lines(doc[pi]) if t.startswith(prefix)
                 and (pi > start[0] or r.y0 > start[1])]
        if cands:
            return (pi, min(cands)[0])
    raise SystemExit(f'heading not found: {prefix!r} after {start}')


def content_boxes(page):
    H = page.rect.height
    boxes = []
    for t, r in lines(page):
        if r.y0 > H - 40 or (r.y0 > H - 50 and re.fullmatch(r'\d+', t)):
            continue  # page number
        boxes.append(r)
    for d in page.get_drawings():
        r = d['rect']
        if r.height < 0.9 * H and r.y0 < H - 40:
            boxes.append(r)
    for img in page.get_image_info():
        boxes.append(pymupdf.Rect(img['bbox']))
    return boxes


def render(doc, a, b, path):
    pieces = []
    for pi in range(a[0], b[0] + 1):
        page = doc[pi]
        H, W = page.rect.height, page.rect.width
        top = a[1] - 4 if pi == a[0] else 0
        bot = b[1] - 4 if pi == b[0] else H
        inside = [r for r in content_boxes(page) if r.y0 >= top - 1 and r.y1 <= bot + 1 and r.y1 > top]
        if not inside:
            continue
        y0 = max(top, min(r.y0 for r in inside) - 6)
        y1 = min(bot, max(r.y1 for r in inside) + 8)
        clip = pymupdf.Rect(20, y0, W - 20, y1)
        pix = page.get_pixmap(matrix=pymupdf.Matrix(ZOOM, ZOOM), clip=clip)
        pieces.append(Image.frombytes('RGB', (pix.width, pix.height), pix.samples))
    if not pieces:
        raise SystemExit('empty ' + path)
    w = max(p.width for p in pieces)
    gap = 12
    h = sum(p.height for p in pieces) + gap * (len(pieces) - 1)
    img = Image.new('RGB', (w, h), 'white')
    y = 0
    for p in pieces:
        img.paste(p, (0, y)); y += p.height + gap
    os.makedirs(os.path.dirname(path), exist_ok=True)
    img.save(path, optimize=True)
    return img.size, len(pieces)


SPECS += [
 ('96985df7-Q2_Complete_Exam_Preparation_Guide.pdf', 'module2/io', [
   ('2.1 Seven-segment', 'module2/io/item9b_2019-03-13_Q2b.png'),
   ('2.2 Twinkle', 'module2/io/item8a_2019-01-12_Q2a.png'),
   ('2.3 Get switch', 'module2/io/item10a_2019-06-05_Q2a.png'),
   ('2.4 Pocket', 'module2/io/item11a_2020-01-13_Q2a.png'),
   ('2.5 Buttons', 'module2/io/item12b_2020-03-11_Q2b.png'),
   ('2.6 Translate', 'module2/io/item13b_2020-06-05_Q2b.png'),
   ('3. Older MIPS exam solutions', 'module2/io/00_overview_MIPS_versus_RISC-V.png'),
   ('3.2 Control LED', 'module2/io/item1a_2016-06-09_Q2a.png'),
   ('3.3 Read GPIO', 'module2/io/item2b_2017-01-12_Q2b.png'),
   ('3.4 Extract', 'module2/io/item3a_2017-03-16_Q2a.png'),
   ('3.5 Missing C while', 'module2/io/item4a_2017-06-08_Q2a.png'),
   ('3.6 Translate the while', 'module2/io/item4b_2017-06-08_Q2b.png'),
   ('3.7 Polling', 'module2/io/item5a_2018-01-15_Q2a.png'),
   ('3.8 Turn two', 'module2/io/item6a_2018-03-15_Q2a.png'),
   ('3.9 Missing C expression', 'module2/io/item7a_2018-06-05_Q2a.png'),
   ('3.10 Translate complete', 'module2/io/item7b_2018-06-05_Q2b.png'),
   ('4. All true/false', None),
   ('4.1 Exam', 'module2/io/item2a_2017-01-12_Q2a.png'),
   ('4.2 Exam', 'module2/io/item3b_2017-03-16_Q2b.png'),
   ('4.3 Exam', 'module2/io/item4c_2017-06-08_Q2c.png'),
   ('4.4 Exam', 'module2/io/item5b_2018-01-15_Q2b.png'),
   ('4.5 Exam', 'module2/io/item7c_2018-06-05_Q2c.png'),
 ], '5. Theory to memorize'),
 ('0b6e0ef8-Q3_Chat_Answers_With_All_Figures.pdf', 'module3/combinational', [
   ('1. Exam 2019-03-13', 'module3/combinational/item9b_2019-03-13_Q3b.png'),
   ('2. Exam 2018-03-15', 'module3/combinational/item6a_2018-03-15_Q3a.png'),
   ('3. Exam 2018-01-15', 'module3/combinational/item5c_2018-01-15_Q3c.png'),
   ('4. Exam 2017-03-16', 'module3/combinational/item3b_2017-03-16_Q3b.png'),
   ('5. Exam 2017-01-12', 'module3/combinational/item2a_2017-01-12_Q3a.png'),
   ('6. Exam 2016-06-09', 'module3/combinational/item1a_2016-06-09_Q3a.png'),
   ('7. Exam 2020-06-05', 'module3/combinational/item13a_2020-06-05_Q3a.png'),
   ('8. Exam 2020-03-11', 'module3/combinational/item12a_2020-03-11_Q3a.png'),
   ('9. Exam 2020-01-13', 'module3/combinational/item11c_2020-01-13_Q3c.png'),
   ('10. Exam 2019-06-05', 'module3/combinational/item10b_2019-06-05_Q3b.png'),
   ('11. Exam 2019-06-05', 'module3/combinational/item10a_2019-06-05_Q3a.png'),
   ('Exam cheat sheet', 'module3/combinational/99_summary_Q3_Chat_Answers_With_All_Figures.png'),
   ('12. Exam 2019-03-13', 'module3/theory/item9c_2019-03-13_Q3c.png'),
   ('13. Exam 2017-01-12', 'module3/theory/item2c_2017-01-12_Q3c.png'),
   ('14. Exam 2019-01-12', 'module3/arithmetic/item8b_2019-01-12_Q3b.png'),
   ('15. Exam 2018-01-15', 'module3/arithmetic/item5b_2018-01-15_Q3b.png'),
   ('16. Exam 2017-06-08', 'module3/arithmetic/item4b_2017-06-08_Q3b.png'),
 ], 'Miscellaneous exam cheat sheet', 'module3/arithmetic'),
 ('2fd16b2d-Q3_memory_worked_solutions.pdf', 'module3/sequential', [
   ('2. Question 2019-03-13', 'module3/sequential/item9a_2019-03-13_Q3a.png'),
   ('3. Question 2018-06-05', 'module3/sequential/item7a_2018-06-05_Q3a.png'),
   ('4. Question 2018-03-15', 'module3/sequential/item6b_2018-03-15_Q3b.png'),
   ('5. Question 2017-06-08', 'module3/sequential/item4c_2017-06-08_Q3c.png'),
   ('6. Question 2017-03-16', 'module3/sequential/item3a_2017-03-16_Q3a.png'),
   ('7. Question 2016-06-09 (d)', 'module3/sequential/item1d_2016-06-09_Q3d.png'),
   ('8. Question 2016-06-09 (b)', 'module3/sequential/item1b_2016-06-09_Q3b.png'),
   ('9. Question 2020-03-11', 'module3/sequential/item12c_2020-03-11_Q3c.png'),
   ('10. Question 2020-01-13', 'module3/sequential/item11a_2020-01-13_Q3a.png'),
 ], '11. Exam cheat sheet'),
 ('549bc3e1-register_file_all_12_solutions-1.pdf', 'module3/register_file', [
   ('Question 1 –', 'module3/register_file/item10c_2019-06-05_Q3c.png'),
   ('Question 2 –', 'module3/register_file/item8a_2019-01-12_Q3a.png'),
   ('Question 3 –', 'module3/register_file/item7b_2018-06-05_Q3b.png'),
   ('Question 4 –', 'module3/register_file/item5a_2018-01-15_Q3a.png'),
   ('Question 5 –', 'module3/register_file/item4a_2017-06-08_Q3a.png'),
   ('Question 6 –', 'module3/register_file/item3c_2017-03-16_Q3c.png'),
   ('Question 7 –', 'module3/register_file/item2b_2017-01-12_Q3b.png'),
   ('Question 8 –', 'module3/register_file/item1c_2016-06-09_Q3c.png'),
   ('Question 9 –', 'module3/register_file/item13c_2020-06-05_Q3c.png'),
   ('Question 10 –', 'module3/register_file/item13b_2020-06-05_Q3b.png'),
   ('Question 11 –', 'module3/register_file/item12b_2020-03-11_Q3b.png'),
   ('Question 12 –', 'module3/register_file/item11b_2020-01-13_Q3b.png'),
 ], 'Register file interactive practice'),
 ('77452a97-Q4_Data_Hazards_Chat_Solutions.pdf', 'module4/hazards', [
   ('2. Question 2019-06-05', 'module4/hazards/item10b_2019-06-05_Q4b.png'),
   ('3. Question 2019-03-13', 'module4/hazards/item9b_2019-03-13_Q4b.png'),
   ('4. Question 2019-01-12', 'module4/hazards/item8b_2019-01-12_Q4b.png'),
   ('5. Question 2018-06-05', 'module4/hazards/item7b_2018-06-05_Q4b.png'),
   ('6. Question 2018-03-15', 'module4/hazards/item6a_2018-03-15_Q4a.png'),
   ('7. Question 2018-01-15', 'module4/hazards/item5b_2018-01-15_Q4b.png'),
   ('8. Question 2017-06-08', 'module4/hazards/item4b_2017-06-08_Q4b.png'),
   ('9. Question 2017-03-16', 'module4/hazards/item3a_2017-03-16_Q4a.png'),
   ('10. Question 2017-01-12', 'module4/hazards/item2b_2017-01-12_Q4b.png'),
   ('11. Question 2016-06-09', 'module4/hazards/item1c_2016-06-09_Q4c.png'),
   ('12. Question 2020-06-05', 'module4/hazards/item13b_2020-06-05_Q4b.png'),
   ('13. Question 2020-03-11', 'module4/hazards/item12a_2020-03-11_Q4a.png'),
   ('14. Question 2020-01-13', 'module4/hazards/item11b_2020-01-13_Q4b.png'),
 ], 'Exam cheat sheet'),
 ('9993d53b-Q4_ALU_Processor_Design_All_14_Solutions.pdf', 'module4/datapath', [
   ('1. 2019-03-13', 'module4/datapath/item9a_2019-03-13_Q4a.png'),
   ('2. 2019-01-12', 'module4/datapath/item8a_2019-01-12_Q4a.png'),
   ('3. 2018-06-05', 'module4/datapath/item7a_2018-06-05_Q4a_riscv.png'),
   ('4. 2018-03-15', 'module4/datapath/item6b_2018-03-15_Q4b_riscv.png'),
   ('5. 2018-01-15', 'module4/datapath/item5a_2018-01-15_Q4a_riscv.png'),
   ('6. 2017-06-08', 'module4/datapath/item4a_2017-06-08_Q4a_riscv.png'),
   ('7. 2017-03-16', 'module4/datapath/item3b_2017-03-16_Q4b_riscv.png'),
   ('8. 2020-06-05', 'module4/datapath/item13a_2020-06-05_Q4a.png'),
   ('9. 2020-03-11', 'module4/datapath/item12b_2020-03-11_Q4b.png'),
   ('10. 2020-01-13', 'module4/datapath/item11a_2020-01-13_Q4a.png'),
   ('11. 2019-06-05', 'module4/datapath/item10a_2019-06-05_Q4a.png'),
   ('Part 2 – The three special', 'module4/alu/00_overview_ALU_function_table.png'),
   ('12. 2017-01-12', 'module4/alu/item2a_2017-01-12_Q4a_riscv.png'),
   ('13. 2016-06-09', 'module4/alu/item1b_2016-06-09_Q4b.png'),
   ('14. 2016-06-09', 'module4/alu/item1a_2016-06-09_Q4a.png'),
 ], 'Interactive ALU practice'),
]

ONLY = sys.argv[2:]  # optional: substrings of pdf names to (re)build

for spec in SPECS:
    pdf, topic, heads, terminal = spec[:4]
    sumtopic = spec[4] if len(spec) > 4 else topic
    if ONLY and not any(o in pdf for o in ONLY):
        continue
    doc = pymupdf.open(UP + pdf)
    pos = (0, -1)
    bounds = []
    for prefix, rel in heads:
        pos = find(doc, prefix, pos)
        bounds.append((pos, rel))
    endpos = find(doc, terminal, pos)
    tag = os.path.splitext(pdf.split('-', 1)[1])[0]
    print(render(doc, (0, 0), bounds[0][0], f'{OUT}/{topic}/00_overview_{tag}.png'), 'overview', tag)
    for i, (p, rel) in enumerate(bounds):
        if rel is None:
            continue
        nxt = bounds[i + 1][0] if i + 1 < len(bounds) else endpos
        print(render(doc, p, nxt, f'{OUT}/{rel}'), rel)
    last = (len(doc) - 1, doc[-1].rect.height + 10)
    print(render(doc, endpos, last, f'{OUT}/{sumtopic}/99_summary_{tag}.png'), 'summary', tag)
