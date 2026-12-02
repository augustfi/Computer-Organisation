# RISC-V versions of the 2016–2018 (MIPS) exam questions

The exams from 2016-06-09 to 2018-06-05 (items 1–7) were written for MIPS. The course now uses
32-bit RISC-V, so each question that uses MIPS is given here in a RISC-V version.
Each section links to the cropped original. Only the parts that change are rewritten. The rest of
the question (sizes, addresses, point values) is the same as in the image.

Only the questions are translated. The official solutions in `../exams/*s.pdf` are MIPS answers,
so a RISC-V answer can differ (machine code, register numbers, delay slots).

## How the translation is done

| MIPS | RISC-V |
|---|---|
| `$zero`, `$0` | `zero` |
| `$t0`–`$t6`, `$s0`–`$s7` | `t0`–`t6`, `s0`–`s7` |
| `$t7`, `$t8`, `$t9`, `$at` | a free `t` register (named in each question; `$t8` → `t6`, as in `module1_machine_code.c`) |
| `$a0`–`$a3` | `a0`–`a3` |
| `$v0` (return value) | `a0`. When `a0` is also an argument, the code is rewritten so that it still works. |
| `jr $ra` | `jalr zero,0(ra)` (pseudo: `ret`) |
| `lui $r,0x1001` (16-bit upper) | `lui r,0x10010` (20-bit upper), so the register gets the same value 0x10010000 |
| `mulu`, `div` + `mflo` | `mul`, `div rd,rs1,rs2` |
| branch delay slots | RISC-V has none. Questions that depend on them are marked. |
| 16-bit immediates | RISC-V I-type immediates are 12 bits (−2048…2047). Values that don't fit are marked and changed. |
| MIPS datapath (Jump, RegDst, MemToReg, `<<2`) | the RISC-V single-cycle datapath from item 8(a) ([image](module4/datapath/item8a_2019-01-12_Q4a.png)): A1 = `19:15`, A2 = `24:20`, A3 = `11:7`, Extend (`ImmSrc`), `ResultSrc`, `PCSrc`, and `PCTarget = PC + ImmExt` with no `<<2` |

---

## Module 1

### Item 1(a), 2016-06-09 — [image](module1/assembly/item1a_2016-06-09_Q1a_riscv.png)
Consider the following RISC-V assembly function, which has two input parameters and one return value.
Translate the assembly code into a correct C function. (5 points)
```
foo:
        lw    t0,0(a0)
        add   t0,t0,a1
        sw    t0,0(a0)
        addi  a0,t0,0
        jalr  zero,0(ra)
```
*Change:* MIPS returned the value in `$v0`. In RISC-V the return value is in `a0`, and `a0` is also the pointer, so the code adds `t0` and one copy instruction.

### Item 1(b), 2016-06-09 — [image](module1/machine_code/item1b_2016-06-09_Q1b_riscv.png)
Consider the following 32-bit RISC-V instruction. State the machine code, expressed as a hexadecimal number. (3 points)
`sw t3,-8(a0)`

### Item 2(a), 2017-01-12 — [image](module1/machine_code/item2a_2017-01-12_Q1a_riscv.png)
Write out the complete RISC-V instruction, including operands, for the machine code `0xff940e13`. (3 points)
*Change:* MIPS `0x220bfff9` is `addi $t3,$s0,-7`. `0xff940e13` is the same instruction in RISC-V.

### Item 3(b), 2017-03-16 — [image](module1/machine_code/item3b_2017-03-16_Q1b_riscv.png)
Suppose register `t0` contains value 0x10008040. Write out the machine code for the RISC-V instruction
that loads a word from the main memory at address 0x10008048 and stores the result in register `s1`.
The instruction should make use of register `t0`. Answer as a hexadecimal value. (3 points)

### Item 4(a), 2017-06-08 — [image](module1/machine_code/item4a_2017-06-08_Q1a_riscv.png)
Suppose certain registers of a RISC-V processor contain the following values:
`t2 = 0x0000ff13, t3 = 0x12a30002, s0 = 0x7680bbee`.
Suppose now that the processor executes an instruction with the machine code `0x01c3c433`.
State which of the three registers has changed, and what the updated value is. (3 points)
*Change:* MIPS `0x014b8026` is `xor $s0,$t2,$t3`. `0x01c3c433` is `xor s0,t2,t3`.

### Item 5(a), 2018-01-15 — [image](module1/c_programming/item5a_2018-01-15_Q1a_riscv.png)
Same question, with "compiled and executed on a 32-bit RISC-V machine" in place of "32-bit x86 machine". Nothing else changes.

### Item 5(b), 2018-01-15 — [image](module1/machine_code/item5b_2018-01-15_Q1b_riscv.png)
Suppose the following 32-bit RISC-V instruction is stored in memory at address 0x4000aaf0 in little-endian format.
`lw s6,-11(t6)`
Which byte values are then stored at addresses 0x4000aaf0 to 0x4000aaf3? (4 points)
*Change:* `$t8` becomes `t6`.

### Item 6(b), 2018-03-15 — [image](module1/machine_code/item6b_2018-03-15_Q1b_riscv.png)
```
        addi  t1,zero,5
loop:   addi  t1,t1,-1
        bne   t1,zero,loop
```
Write down the machine code for the `bne` instruction. Answer as a 32-bit hexadecimal number. (4 points)

### Item 7(a), 2018-06-05 — [image](module1/machine_code/item7a_2018-06-05_Q1a_riscv.png)
Write down the machine code for the following 32-bit RISC-V instruction. Answer as a hexadecimal number. (3 points)
`addi t3,t6,-23` (`$t8` becomes `t6`)

---

## Module 2

### Item 1(a), 2016-06-09 — [image](module2/io/item1a_2016-06-09_Q2a_riscv.png)
Same LED setup (GPIO port at 0xccbb0000, LED 0 to 7 in bits 0 to 7). Consider the following incomplete RISC-V assembly code.
```
led3:
        -- Insert one instruction here
        lw    t0,0(t1)
        -- Insert several instructions here
```
The argument is in register `a0` (0 = turn LED 3 off, 1 = turn LED 3 on). The other LEDs must not change.
No new labels, and only native RISC-V instructions (no pseudo instructions). (5 points)

### Item 2(b), 2017-01-12 — [image](module2/io/item2b_2017-01-12_Q2b_riscv.png)
Translate the C function `get_status` into a correct function in 32-bit RISC-V assembly, including function labels and correct calling conventions. (4 points)

### Item 3(a), 2017-03-16 — [image](module2/io/item3a_2017-03-16_Q2a_riscv.png)
Suppose you have a RISC-V-based 32-bit microprocessor where a GPIO port at address 0xffff0044 is configured as an input port.
Write a RISC-V assembly function called `readval` that reads the port, extracts bits 11 to 4, and returns them as the 8 least
significant bits (the other 24 bits must be 0). Follow the RISC-V calling convention. No pseudo instructions. (4 points)

### Item 4(b), 2017-06-08 — [image](module2/io/item4b_2017-06-08_Q2b_riscv.png)
Translate the complete C code from item 4(a) into RISC-V assembly code, including the missing C code expression.
No pseudo instructions. (4 points)

### Item 5(a), 2018-01-15 — [image](module2/io/item5a_2018-01-15_Q2a_riscv.png)
Construct a RISC-V assembly function called `check_button`. Everything else is the same (button at 0xffff0230, bit 5; LED at 0xffffaa10, bit 2). (5 points)

### Item 6(a), 2018-03-15 — [image](module2/io/item6a_2018-03-15_Q2a_riscv.png)
Write down the RISC-V code for a 32-bit RISC-V processor that turns on LED lights 1 and 2 and turns off LED lights 3 and 4
(port 0xb8004d00, bits 9 to 6). No pseudo instructions. Don't change any of the other 16 least significant bits. (5 points)

### Item 6(b), 2018-03-15 — [image](module2/timer/item6b_2018-03-15_Q2b_riscv.png)
Same question with "32-bit RISC-V processor". The timer part doesn't depend on the ISA.

### Item 7(b), 2018-06-05 — [image](module2/io/item7b_2018-06-05_Q2b_riscv.png)
Translate the complete C code from item 7(a) into RISC-V assembly code, including the missing expression `XXX`.
No pseudo instructions. (4 points)

---

## Module 4

### Redrawn datapath questions (RISC-V figure + worked solution)

Each of these is one image: the RISC-V single-cycle datapath with the letters moved to the matching RISC-V wires,
the question, and a worked RISC-V solution. These solutions were worked out here (the official ones are for MIPS).

| Question | Image | RISC-V answer |
|---|---|---|
| 2017-01-12 Q4(a) | [item2a_..._riscv.png](module4/alu/item2a_2017-01-12_Q4a_riscv.png) | `ori a0,s4,0x122` |
| 2017-03-16 Q4(b) | [item3b_..._riscv.png](module4/datapath/item3b_2017-03-16_Q4b_riscv.png) | A = 0x1c, B = 0x305502d4, C = unknown, D = 0xfffffff9, t3 = unknown |
| 2017-06-08 Q4(a) | [item4a_..._riscv.png](module4/datapath/item4a_2017-06-08_Q4a_riscv.png) | A = 5, B = 8, C = 0, D = unknown, E = 0x40001121 |
| 2018-01-15 Q4(a) | [item5a_..._riscv.png](module4/datapath/item5a_2018-01-15_Q4a_riscv.png) | A = 7, B = 0xfffffffd, C = 9, D = 1, E = unknown |
| 2018-03-15 Q4(b) | [item6b_..._riscv.png](module4/datapath/item6b_2018-03-15_Q4b_riscv.png) | A = 0x3f0, B = unknown, C = unknown, D = unknown, E = 0x9 |
| 2018-06-05 Q4(a) | [item7a_..._riscv.png](module4/datapath/item7a_2018-06-05_Q4a_riscv.png) | A = 0, B = unknown, C = 0xfffffff3, D = 0x9, E = 0x40002234 |

### Item 1(a), 2016-06-09 — [image](module4/alu/item1a_2016-06-09_Q4a_riscv.png)
Same ALU and values. For each of the three cases, give an example of a **RISC-V** instruction that uses the ALU function. (3 points)

### Item 1(b), 2016-06-09 — [image](module4/alu/item1b_2016-06-09_Q4b_riscv.png)
Suppose instruction `sb t0,-5(s0)` is executing on a single-cycle RISC-V processor. `t0` contains 0xaa113300 and
`s0` contains 0x11118888. The processor uses the ALU above. What are then the values of A, F, and Y? Answer in hexadecimal. (3 points)

### Item 1(c), 2016-06-09 — [image](module4/hazards/item1c_2016-06-09_Q4c_riscv.png)
```
lb  t0,8(s0)
lw  s0,8(t0)
```
Executed on a 32-bit RISC-V processor with a five-stage pipeline. Which register is involved in the hazard, and what is
the most efficient way to solve it? (2 points)

### Item 2(a), 2017-01-12 — [image](module4/alu/item2a_2017-01-12_Q4a_riscv.png)
Use the RISC-V single-cycle datapath from item 8(a) and the same ALU. The signals are:
A = instruction bits 19:15 (into A1), B = bits 24:20 (into A2), C = bits 11:7 (into A3), D = `ALUSrc`,
E = `ALUControl` (the ALU's F signal), F = `MemWrite`, G = `ImmExt` (the Extend output), H = `RD2` (into the data memory's WD).

A=10100, B=00010, C=01010, D=1, E=001, F=0, G=0x00000122, H=0xffff2310.

Which instruction is currently being executed? Answer with the complete instruction, including arguments. (4 points)
*Change:* MIPS has no `11:7` field and puts rt in `20:16`. The values are re-encoded for RISC-V. The MIPS answer was `ori $a0,$s4,0x122`, and the RISC-V answer is `ori a0,s4,0x122`. In an I-type instruction, B holds the low 5 bits of the immediate.

### Item 2(b), 2017-01-12 — [image](module4/hazards/item2b_2017-01-12_Q4b_riscv.png)
```
addi  t0,s0,1
lw    t0,-8(s0)
sw    t1,-4(t0)
or    t0,s0,t0
```
32-bit 5-stage pipelined RISC-V processor. State which instructions cause the hazards, the kind of hazard, the registers
involved, and how the hazards are best solved. (4 points)

### Item 3(a), 2017-03-16 — [image](module4/hazards/item3a_2017-03-16_Q4a_riscv.png)
```
        addi  t0,t1,8
        lw    t1,4(s0)
        bne   s0,t2,next
        ori   s0,zero,0x4
next:
        andi  t0,t2,0x33
```
`s0` = 0x100020ff before, `t2` is unknown. Questions i to iii are the same.
**Depends on delay slots:** the MIPS question assumes branch delay slots. RISC-V has none, so `ori` is skipped when the
branch is taken. The answer to ii becomes "0x4 or 0x100020ff (unknown)", as `module4_theory.md` explains.

### Item 3(b), 2017-03-16 — [image](module4/datapath/item3b_2017-03-16_Q4b_riscv.png)
Use the RISC-V single-cycle datapath from item 8(a). The processor executes `lb t3,-7(s0)` at address 0x004000f0.
`t3` = 0x20040144 and `s0` = 0x305502db. Signals:
A = `A3` (instruction bits 11:7), B = `ALUResult` (into the `ResultSrc` mux, input 0), C = `Result` (mux output into WD3),
D = `ImmExt` going into the `PCTarget` adder.
What are A, B, C, D, and the value of `t3` after the instruction? Answer in hex, or `unknown`. (5 points)
*Change:* the MIPS figure had A at the RegDst mux output and D after `<<2`. RISC-V has neither, so those letters move to the nearest equivalent wire.

### Item 4(a), 2017-06-08 — [image](module4/datapath/item4a_2017-06-08_Q4a_riscv.png)
Use the RISC-V single-cycle datapath from item 8(a). PC = 0x40001000 and `addi t0,s0,0x121` is executing. Signals:
A = `A3` (bits 11:7), B = `A1` (bits 19:15), C = `PCSrc` (Branch AND Zero output), D = `Result` (into WD3),
E = `PCTarget` (adder output). Answer `unknown` where a value can't be determined. (5 points)

### Item 4(b), 2017-06-08 — [image](module4/hazards/item4b_2017-06-08_Q4b_riscv.png)
32-bit RISC-V processor, 5-stage pipeline. Replace `# Missing instruction` with an instruction that causes two data hazards
(`lw`→missing and missing→`xor`). State how both are best solved. (3 points)
```
lw   s1,20(t0)
# Missing instruction
xor  s2,t0,t3
```

### Item 5(a), 2018-01-15 — [image](module4/datapath/item5a_2018-01-15_Q4a_riscv.png)
Use the RISC-V single-cycle datapath from item 8(a). `lw t2,-3(s1)` is executing. Signals:
A = `A3` (bits 11:7), B = `ImmExt` (into the `ALUSrc` mux, input 1), C = `A1` (bits 19:15), D = `ResultSrc`, E = `Result` (into WD3).
Answer `unknown` where a value can't be determined. (5 points)

### Item 5(b), 2018-01-15 — [image](module4/hazards/item5b_2018-01-15_Q4b_riscv.png)
```
1   addi  t1,zero,0x30
2   lw    t2,0(t1)
3   sw    t2,-232(zero)
4   addi  t2,zero,100
```
32-bit RISC-V, 5-stage pipeline. Which data hazards exist? For each: i) which two lines, ii) which register, iii) the most efficient fix. (3 points)
*Change:* MIPS `0xff18` is the 16-bit offset −232. RISC-V writes it as `-232`.

### Item 6(a), 2018-03-15 — [image](module4/hazards/item6a_2018-03-15_Q4a_riscv.png)
```
        addi  t1,zero,5
foo:
        lw    t0,0x1b0(zero)
        sw    t0,0x2b0(zero)
        beq   t1,zero,foo
```
How many control hazards and data hazards exist? Which registers are involved? (3 points)
*Change:* the offsets 0x1fb0 and 0x2fb0 don't fit in a 12-bit RISC-V immediate, so they are changed to 0x1b0 and 0x2b0. The hazards stay the same.

### Item 6(b), 2018-03-15 — [image](module4/datapath/item6b_2018-03-15_Q4b_riscv.png)
Use the RISC-V single-cycle datapath from item 8(a). The first three lines have executed and `slt` is executing:
```
addi  t0,zero,0x3f
slli  t1,t0,4
sub   s0,t1,t2
slt   s1,s0,t1
```
Signals: A = `RD2` going into the data memory's WD, B = `PCTarget` (adder output), C = `Result` (into WD3),
D = `ImmExt`, E = `A3` (bits 11:7). Answer in hex, or `unknown`. (5 points)
*Change:* the MIPS `sll` is `slli` in RISC-V. The MIPS note about the `shamt` field is dropped. Note that for an R-type
instruction, the RISC-V Extend output depends on `ImmSrc`, which is a don't-care here.

### Item 7(a), 2018-06-05 — [image](module4/datapath/item7a_2018-06-05_Q4a_riscv.png)
Use the RISC-V single-cycle datapath from item 8(a). `lw s1,-13(a0)` is executing at address 0x40002230. Signals:
A = `PCSrc` (Branch AND Zero output), B = `RD1` (SrcA), C = `ImmExt` going into the `PCTarget` adder, D = `A3` (bits 11:7),
E = `PCNext` (the `PCSrc` mux output going into the PC register). Answer in hex, or `unknown`. (5 points)

### Item 7(b), 2018-06-05 — [image](module4/hazards/item7b_2018-06-05_Q4b_riscv.png)
```
        lw    t1,4(s0)
        slt   t1,s0,t2
        beq   t1,s1,next
        add   t1,s0,s1
next:
```
32-bit 5-stage pipelined RISC-V, with the `beq` comparison in the decode stage. Which data hazards exist,
which instructions and registers are involved, and how can they be solved? (3 points)

---

## Module 5

### Item 1(a), 2016-06-09 — [image](module5/cache_sim/item1a_2016-06-09_Q5a_riscv.png)
Same question, with "a 32-bit pipelined RISC-V processor" and "six RISC-V instructions".

### Item 1(c), 2016-06-09 — [image](module5/theory/item1c_2016-06-09_Q5c_riscv.png)
RISC-V processor with separate data and instruction caches, executing `lw t0,0(t1)`. Same question.

### Item 2(b), 2017-01-12 — [image](module5/cache_sim/item2b_2017-01-12_Q5b_riscv.png)
Same caches, and `lui` is at address 0x20004000.
```
        lui   s0,0x12342
        ori   s0,s0,0x000
        addi  t0,zero,20
loop:
        add   t1,t0,s0
        lw    t2,-4(t1)
        addi  t0,t0,-4
        bne   t0,zero,loop
```
*Change:* MIPS builds `s0` = 0x12342000 with `lui 0x1234` + `ori 0x2000`. RISC-V's `lui` does it in one instruction,
and 0x2000 doesn't fit a 12-bit immediate. The `ori` stays as a filler, so there are still 7 instructions at the same addresses.

### Item 3(c), 2017-03-16 — [image](module5/cache_sim/item3c_2017-03-16_Q5c_riscv.png)
Same question on a 32-bit RISC-V processor.

### Item 4(b), 2017-06-08 — [image](module5/cache_sim/item4b_2017-06-08_Q5b_riscv.png)
Same question. The only memory access is `lb t0,-4(t1)`, and `t1` starts at 0x60000006.

### Item 5(a), 2018-01-15 — [image](module5/cache_fields/item5a_2018-01-15_Q5a_riscv.png)
Same question on a 32-bit RISC-V processor.

### Item 5(b), 2018-01-15 — [image](module5/cache_sim/item5b_2018-01-15_Q5b_riscv.png)
Same question on a 32-bit RISC-V processor.

### Item 7(b), 2018-06-05 — [image](module5/cache_sim/item7b_2018-06-05_Q5b_riscv.png)
```
lui  t0,0x10010
lw   t1,0x0(t0)
lw   t1,0x8(t0)
lw   t1,0x14(t0)
```
Same caches and questions. *Change:* MIPS `lui $t0,0x1001` is `lui t0,0x10010`, so `t0` = 0x10010000 in both.

---

## Part II

### 2016-06-09 Q9 — [image](part2/2016-06-09_Q9_riscv.png)
Implement a recursive factorial function `fact` in RISC-V assembly. `n` is in `a0`, the result is returned in `a0`,
and registers are saved on the stack according to the RISC-V calling convention. `a0` is an unsigned integer. (10 points)

### 2017-01-12 Q9 — [image](part2/2017-01-12_Q9_riscv.png)
Same processor and caches (RISC-V, 5-stage). First instruction at 0x00400104.
```
        lui   t0,0x10010
        addi  t1,zero,0
        addi  t4,zero,10
        xor   s2,s2,s2
        lui   t3,0x10008       # extra: t3 = t0 - 0x8000
foo:
        slli  t5,t1,2
        add   t2,t0,t5
        add   t6,t3,t5         # extra
        lw    s0,0(t6)
        lw    s1,0(t2)
        add   s2,s2,s1
        add   s2,s2,s0
        addi  t1,t1,1
        bne   t1,t4,foo
```
*Change:* MIPS `lw $s0,0x8000($t2)` uses offset −32768, which doesn't fit a 12-bit immediate. RISC-V needs a second base
register, which adds 2 instructions. The data addresses stay the same, but the instruction count, the I-cache result and the CPI
differ from the official solution. `$at` becomes `t5`.

### 2017-03-16 Q8 — [image](part2/2017-03-16_Q8_riscv.png)
```
fact:
        beq   zero,a0,turn
        addi  sp,sp,-8
        sw    ra,4(sp)
        sw    a0,0(sp)
        addi  a0,a0,-1
        jal   ra,fact
        lw    t0,0(sp)
        mul   a0,a0,t0
        lw    ra,4(sp)
        addi  sp,sp,8
        jalr  zero,0(ra)
turn:
        addi  a0,zero,1
        jalr  zero,0(ra)
```
Same caches, the `beq` is at 0x0040000c, `a0` = 4 and `sp` = 0x7ffffffc before the call. Same question (data and instruction cache miss rates).
*Change:* `$v0` becomes `a0`, and the saved `n` is reloaded into `t0` instead of `$a0`. There are still 13 instructions.

### 2017-03-16 Q9 — [image](part2/2017-03-16_Q9_riscv.png)
This question is about C. Only the phrase "MIPS" changes, if it appears in the parts not shown here. Everything else is unchanged.

### 2017-06-08 Q8 — [image](part2/2017-06-08_Q8_riscv.png)
`foo2` in RISC-V. Execution is without delay slots.
```
foo2:   addi  t0,zero,0
        addi  t2,zero,2
l1:     slt   t6,t0,a1
        beq   t6,zero,e1
        addi  t1,zero,2
l2:     slt   t6,t1,t2
        beq   t6,zero,e2
        div   t6,t2,t1
        mul   t6,t6,t1
        bne   t6,t2,e3
        addi  t1,zero,2
        addi  t2,t2,1
e3:     addi  t1,t1,1
        ...                    (the rest as in the image, with the same register names without "$")
e2:     slli  t6,t0,2
        add   t6,t6,a0
        sw    t2,0(t6)
        addi  t0,t0,1
        addi  t2,t2,1
        ...
e1:     slli  t6,t0,2
        add   t6,t6,a0
        addi  t0,zero,0
        sw    t0,0(t6)
        jalr  zero,0(ra)
```
*Change:* MIPS `div $t2,$t1` + `mflo $t6` become one RISC-V instruction, `div t6,t2,t1`, so the listing is one instruction shorter.
(a) Translate function `foo1` into 32-bit RISC-V assembly. No pseudo instructions. Follow the RISC-V calling convention.

### 2017-06-08 Q9 — [image](part2/2017-06-08_Q9_riscv.png)
Same question for the RISC-V `foo2` above (single-cycle 32-bit RISC-V, same caches, first instruction at 0x00400108).
Because the listing is one instruction shorter, the answer differs from the official MIPS solution.

### 2018-01-15 Q8 — [image](part2/2018-01-15_Q8_riscv.png)
```
        lui   t0,0x10010
        addi  t2,zero,0
        addi  t3,zero,6
        addi  t5,t0,0
loop:
        lb    t1,-1(t0)
        addi  t0,t0,2
        add   t2,t2,t1
        add   t4,t3,t5
        lb    t1,0(t4)
        add   t2,t2,t1
        addi  t3,t3,-1
        bne   t3,zero,loop
```
Single-cycle 32-bit RISC-V. Same caches, and `lui` is at 0x4000101c. Same question.
*Change:* MIPS `add $t0,$t0,2` (an assembler shorthand for `addi`) is written `addi`.

### 2018-03-15 Q8 — [image](part2/2018-03-15_Q8_riscv.png)
```
foo:
        addi  t0,zero,1
        addi  t6,zero,0          # count (was $v0)
outer:
        beq   t0,zero,exitout
        addi  t1,zero,0
        add   t2,zero,a0
        addi  t0,zero,0
inner:  addi  t3,a1,-1
        slt   t4,t1,t3
        beq   t4,zero,outer
        addi  t6,t6,1
        lw    t3,0(t2)
        lw    t4,4(t2)
        slt   t5,t4,t3
        beq   t5,zero,skip
        lw    t3,0(t2)
        lw    t4,4(t2)
        sw    t4,0(t2)
        sw    t3,4(t2)
        addi  t0,zero,1
skip:   addi  t2,t2,4
        addi  t1,t1,1
        ...                      (the jump back to inner, as in the image)
exitout:
        addi  a0,t6,0
        jalr  zero,0(ra)
```
**Depends on delay slots:** the MIPS code has a `sll $t0,$t0,0` (no-op) in each branch delay slot. RISC-V has no delay
slots, so they are removed. The cache, CPI and branch-prediction parts then give different numbers than the official solution.
`$t7`, `$t8`, `$t9` become `t5`, `t3`, `t4`. `$v0` becomes `t6`, which is copied to `a0` at the end because `a0` holds the array pointer.

### 2018-03-15 Q9 — [image](part2/2018-03-15_Q9_riscv.png)
Translate the RISC-V function from Q8 into C. Same requirements.

### 2018-06-05 Q8 — [image](part2/2018-06-05_Q8_riscv.png)
```
foo:
        addi  t4,zero,0          # sum (was $v0)
        addi  t1,zero,0
outer:
        addi  t2,zero,0
        slt   t0,t1,a1
        beq   t0,zero,exit
inner:
        slt   t0,t2,t1
        beq   t0,zero,skip
body:
        mul   t0,t1,a1
        add   t0,t0,t2
        slli  t0,t0,2
        add   t0,t0,a0
        lw    t3,0(t0)
        add   t4,t4,t3
        addi  t2,t2,1
        ...                      (jump back to inner, as in the image)
skip:
        addi  t1,t1,1
        ...                      (jump back to outer, as in the image)
exit:
        addi  a0,t4,0
        jalr  zero,0(ra)
```
(a) and (b) are the same. The C parameter names must not be RISC-V register names.
*Change:* `$v0` becomes `t4`, which is copied to `a0` at the end. That adds one instruction.

### 2018-06-05 Q9 — [image](part2/2018-06-05_Q9_riscv.png)
Same question for the RISC-V `foo` above (RISC-V 5-stage, no delay slots, predict not taken, `beq` in decode). `addi` is at 0x40002200.
`a1` is one of 0 to 4. Because of the extra `addi a0,t4,0`, the instruction addresses after `exit` shift by 4 compared to the MIPS version.
