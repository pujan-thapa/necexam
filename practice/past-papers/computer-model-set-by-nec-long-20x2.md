> Source: https://nec-license.gitbook.io/books/questions-sets/model-set-computer-engineering-by-nec/long-questions-20-2-40-marks.md
> What: Model Set (Computer Engineering, NEC) — Long questions 20×2 = 40 marks
> Date: NEC official model set (date not stated)

> For the complete documentation index, see [llms.txt](https://nec-license.gitbook.io/books/llms.txt). Markdown versions of documentation pages are available by appending `.md` to page URLs; this page is available as [Markdown](https://nec-license.gitbook.io/books/questions-sets/model-set-computer-engineering-by-nec/long-questions-20-2-40-marks.md). Agents can also search and read this documentation through its [MCP server](https://nec-license.gitbook.io/books/~gitbook/mcp).

# Long Questions (20*2=40 Marks)

### 1. A 10 μH inductor, 40 pF capacitor, and a 628 Ω resistor are connected to form a series RLC circuit. Calculate the Q-factor of this circuit at resonant frequency.

1. 1.0142 × 10⁻⁶
2. 2.50
3. 1.0142 × 10⁻⁹
4. 2.50 × 10⁻³

> ⚠️ **BROKEN QUESTION — do not memorize the answer.** For the values as printed, Q = (1/R)·√(L/C) = √(10 μH / 40 pF)/628 = 500/628 ≈ 0.80 — not among the options; the keyed 2.50 corresponds to L = 100 μH (a typo in the stem), and the explanation's formula Q = R/(ωL) is the reciprocal of the correct series-RLC Q = ωL/R, with no derivation shown. Concept tested: **series RLC Q-factor: Q = ω₀L/R = (1/R)√(L/C), with ω₀ = 1/√(LC)**. Exam tactic: flag in Pass 1; in Pass 2, do not spend more than 60 seconds — with the printed values the correct Q (≈ 0.8) is not listed.

<details>

<summary>Show me the answer</summary>

**Answer:**

**2) 2.50**

**Explanation:**

The **Q-factor** of a series RLC circuit is given by:\
Q = R/(ω L)\
Where:

* R = 628 Ω
* L = 10 μ H = 10 × 10⁻⁶ H
* ω = 2 π f0 (angular frequency)
* Resonant frequency f0 = 1/(2 π √LC)

After calculating the resonant frequency, the **Q-factor** is approximately **2.50**.

(Note: this explanation is unreliable — see warning above.)

</details>

***

### 2. A 400 mH coil of negligible resistance is connected to an AC circuit in which an effective current of 6 mA is flowing. Find out the voltage across the coil if the frequency is 1000 Hz.

1. 15.07V
2. 15079.67 V
3. 150.79 V
4. 15079 V

<details>

<summary>Show me the answer</summary>

**Answer:**

**1) 15.07V**

**Explanation:**

The voltage across an inductive coil is given by the formula:\
V = I × XL\
Where XL = 2 π f L is the inductive reactance.

* I = 6 mA = 0.006 A
* L = 400 mH = 0.4 H
* f = 1000 Hz

First, calculate the inductive reactance:\
XL = 2 π × 1000 × 0.4 = 2513.27 Ω

Then, the voltage across the coil is:\
V = 0.006 × 2513.27 ≈ 15.07V

</details>

### 3. Convert (312)₈ into decimal:

1. (200)₁₀
2. (202)₁₀
3. (204)₁₀
4. (206)₁₀

<details>

<summary>Show me the answer</summary>

**Answer:**

**3) (204)₁₀**

**Explanation:**

To convert the octal number (312)₈ to decimal:\
(312)_8 = 3 × 8² + 1 × 8¹ + 2 × 8⁰\
= 3 × 64 + 1 × 8 + 2 × 1\
= 192 + 8 + 2 = 204\
Therefore, the decimal equivalent is **(204)₁₀**.

</details>

***

### 4. A microcontroller is running a program with a clock frequency of 8 MHz. The microcontroller receives an interrupt request from an external device that requires 20 cycles to service. What is the time required to service the interrupt?

1. 2.5 µs
2. 20 ns
3. 40 ns
4. 160 ns

<details>

<summary>Show me the answer</summary>

**Answer:**

**1) 2.5 µs**

**Explanation:**

The time per clock cycle is given by:\
Time per cycle = 1/(Clock frequency)\
For a clock frequency of 8 MHz,\
Time per cycle = 1/(8 × 10⁶) = 0.125 μ s

Since the interrupt requires 20 cycles to service:\
Time required to service the interrupt = 20 × 0.125 μ s = 2.5 μ s

Therefore, the time required to service the interrupt is **2.5 µs**.

</details>

### 5. What is the output of the following code snippet?

```c
int x = 7; 
int y = 11; 
printf("%d", ++x % y);
```

1. 7
2. 9
3. 8
4. 4

> ⚠️ **BROKEN QUESTION — do not memorize the answer.** The code pre-increments x to 8 before the modulo, and 8 % 11 = 8 — the explanation itself concludes "the output is 8" (option 3), yet the key is option 4 (= 4), which no correct reading of `++x % y` produces. Concept tested: **pre-increment takes effect before use; % is the remainder after integer division**. Exam tactic: flag in Pass 1; in Pass 2, trace the two lines yourself within 60 seconds — the output is 8.

<details>

<summary>Show me the answer</summary>

**Answer:**

4. 4

**Explanation:**

* The `++x` operation increments `x` before using its value. So, `x` becomes `8`.
* The modulus operator `%` computes the remainder of `x % y`.
* After incrementing, `x = 8`, and `y = 11`, so the expression becomes:\
  8%11=88  % 11 = 88%11=8
* Therefore, the output is **8**.

(Note: this explanation is unreliable — see warning above.)

</details>

### 6. Which of the following correctly defines a default argument in a function in C++?

1. void function (int x = 0, int y);
2. void function (int x, int y = 0, int z);
3. void function (int x = 0, int y, int z);
4. void function (int x, int y=0, int z = 0);

<details>

<summary>Show me the answer</summary>

**Answer:**

**4) void function (int x, int y=0, int z = 0);**

**Explanation:**

* A **default argument** is an argument that has a default value provided in the function declaration.
* In option 4, both `y` and `z` have default values of `0`, which means if no arguments are passed for these parameters, they will take the default value of `0`.
* The order is also correct, as parameters with default values must be placed at the end of the function signature.

</details>

### 7. Which of the following is a mode of transfer in I/O operations that enables the CPU to perform other tasks while the data transfer is taking place?

1. Programmed I/O
2. Interrupt-driven I/O
3. Direct memory access (DMA)
4. Memory-mapped I/O

<details>

<summary>Show me the answer</summary>

**Answer:**

**3) Direct memory access (DMA)**

**Explanation:**

* **Direct Memory Access (DMA)** allows peripherals to transfer data to and from memory without involving the CPU.
* This enables the CPU to perform other tasks while the data transfer takes place.
* In contrast, **Programmed I/O** and **Interrupt-driven I/O** require the CPU's involvement in data transfer, which can interrupt its other tasks.

</details>

### 8. What is the main difference between a real-time operating system (RTOS) and a general-purpose operating system (GPOS)?

1. RTOS is designed for time-critical applications, while GPOS is not
2. RTOS is more complex than GPOS
3. RTOS has more features than GPOS
4. RTOS can run on any type of hardware, while GPOS is designed for specific hardware configurations

<details>

<summary>Show me the answer</summary>

**Answer:**

**1) RTOS is designed for time-critical applications, while GPOS is not**

**Explanation:**

* The main difference between a **real-time operating system (RTOS)** and a **general-purpose operating system (GPOS)** is that **RTOS** is designed to handle time-critical tasks where strict timing constraints must be met.
* A **GPOS** is designed for general-purpose computing tasks and may not always guarantee strict timing or scheduling requirements like an RTOS does.

</details>

### 9. What is the purpose of Address Resolution Protocol (ARP)?

1. To convert IP addresses to MAC addresses
2. To convert MAC addresses to IP addresses
3. To route packets between networks
4. To detect and correct errors in data transmission

<details>

<summary>Show me the answer</summary>

**Answer:**

**1) To convert IP addresses to MAC addresses**

**Explanation:**

* The **Address Resolution Protocol (ARP)** is used to map an **IP address** to a **MAC address** in a local network.
* When a device wants to communicate with another device on the same network, ARP is used to find the MAC address associated with an IP address.

</details>

### 10. Which network layer protocol is used to fragment and reassemble packets that are too large to be transmitted over the network?

1. IP
2. ARP
3. ICMP
4. TCP

<details>

<summary>Show me the answer</summary>

**Answer:**

**1) IP**

**Explanation:**

* The **IP (Internet Protocol)** is responsible for packet fragmentation and reassembly.
* If a packet is too large to be transmitted over a network, IP divides it into smaller fragments for easier transmission and later reassembles them at the destination.

</details>

### 11. Five Equal Capacitors are connected in series have a resultant capacitance of 4µF. When these are Put in parallel and Charged to 400 V, the total Energy stored is:

1. 16 J
2. 8 J
3. 4 J
4. 2 J

> ⚠️ **BROKEN QUESTION — do not memorize the answer.** Five equal capacitors in series giving 4 µF means each is 20 µF; connected in parallel the bank is 100 µF, so E = ½CV² = ½ × 100 µF × (400 V)² = 8 J — which is option 2. The explanation wrongly claims the parallel bank is "20 µF" and then writes ½ × 20 µF × 400² = 4 J (its own numbers actually give 1.6 J), forcing the keyed 4 J. Concept tested: **n equal capacitors in series: C_each = n·C_series; in parallel: C_total = n·C_each; E = ½CV²**. Exam tactic: flag in Pass 1; in Pass 2, recompute within 60 seconds — 8 J is the correct answer.

<details>

<summary>Show me the answer</summary>

**Answer:**

**3) 4 J**

**Explanation:**

* The energy stored in a capacitor is given by the formula:\
  E = 1/2 C V²
* When the capacitors are connected in parallel, their capacitances add up.
* Given the resultant capacitance in series is 4µF, in parallel it becomes **20µF** (since 5 equal capacitors in series result in a capacitance of 4µF, and when connected in parallel, the total capacitance is the sum of the individual capacitances).
* Substituting values:\
  E = 1/2 × 20 × 10⁻⁶ × (400)² = 4 J

(Note: this explanation is unreliable — see warning above.)

</details>

### 12. A 100 µF Capacitor rated for 400 V, 50 Hz has tanδ = 0.01. What will be the rated dielectric loss?

1. 100.5 W
2. 50.2 W
3. 10 W
4. 222 W

<details>

<summary>Show me the answer</summary>

**Answer:**

**2) 50.2 W**

**Explanation:**

* The dielectric loss in a capacitor is given by the formula:\
  P = Vrms² × tanδ × reactance
* First, calculate the **reactance** of the capacitor using:\
  XC = 1/(2 π f C)\
  Where:
  * 
  * 
* After calculating the reactance, use the dielectric loss formula to find the rated loss of the capacitor.

(Note: this explanation is unreliable — the keyed 50.2 W is correct (P = V²·ωC·tanδ = 400² × 2π×50 × 100 µF × 0.01 ≈ 50.2 W), but the explanation's formula "P = V² × tanδ × reactance" multiplies by the reactance instead of dividing by it (which would give ≈ 50.9 kW), and it never completes any numeric calculation. Do not use this explanation to learn the method.)

</details>

### 13. What does the following function do for a given Linked List with the first node as head?

```c
void fun1(struct node* head) 
{ 
  if (head == NULL) 
    return; 
  fun1(head->next); 
  printf("%d ", head->data); 
} 
```

1. Prints all nodes of linked lists
2. Prints all nodes of linked list in reverse order
3. Prints alternate nodes of Linked List
4. Prints alternate nodes in reverse order

<details>

<summary>Show me the answer</summary>

**Answer:**

2. Prints all nodes of linked list in reverse order

**Explanation:**

* The function is a recursive function that traverses the linked list from the last node to the first.
* It calls itself for the `next` node before printing the current node's data, which results in printing the nodes in reverse order.

</details>

### 14. Consider the following three processes in the FCFS. What is the average waiting time?

| Process ID | Burst-time | Arrival-time |
| ---------- | ---------- | ------------ |
| P1         | 3          | 0            |
| P2         | 6          | 3            |
| P3         | 6          | 9            |

1. 2
2. 3
3. 4
4. 5

> ⚠️ **BROKEN QUESTION — do not memorize the answer.** Every arrival coincides exactly with the completion of the previous process (P1 runs 0–3, P2 arrives at 3; P2 runs 3–9, P3 arrives at 9), so every process waits 0 — average waiting time = 0, which is not among the options (2/3/4/5). The explanation mistakes arrival times for waiting times (0, 3, 9) and averages them to the keyed 4. Concept tested: **FCFS: waiting time = start time − arrival time; coinciding arrivals ⇒ zero wait**. Exam tactic: flag in Pass 1; in Pass 2, compare start vs. arrival within 60 seconds — the true average is 0.

<details>

<summary>Show me the answer</summary>

**Answer:**

**3) 4**

**Explanation:**

* In **First Come, First Serve (FCFS)** scheduling, the processes are executed in the order they arrive.
* The waiting time is the total time a process spends waiting in the ready queue before it starts executing.
* To calculate the average waiting time, first find the waiting time for each process:
  * Waiting time for P1 = 0 (since it is the first process)
  * Waiting time for P2 = 3 (since it arrives after P1 and waits until P1 finishes)
  * Waiting time for P3 = 9 (since it arrives after P2 and waits until P2 finishes)
* Average waiting time = (0 + 3 + 9)/3 = 4

(Note: this explanation is unreliable — see warning above.)

</details>

### 15. What kind of support is provided by the Code Generation CASE tool?

1. Cross referencing queries and requirements tracing
2. Transformation of design records into application software
3. Compiling, interpreting or applying interactive debugging code
4. Transformation of design records into application software AND Compiling, interpreting or applying interactive debugging code

<details>

<summary>Show me the answer</summary>

**Answer:**

**4) Transformation of design records into application software AND Compiling, interpreting or applying interactive debugging code**

**Explanation:**

* Code Generation CASE (Computer-Aided Software Engineering) tools provide support for automating the transformation of design records into application software.
* They also support the process of compiling, interpreting, or applying interactive debugging code, streamlining software development and enhancing productivity.

</details>

### 16. What is the output of the following C code?

```c
int x = 10, y = 20; 
int *p = &x, *q = &y; 
*p = *q; 
*q = 30;
```

1. x = 10, y = 20
2. x = 20, y = 30
3. x = 30, y = 20
4. x = 30, y = 30

> ⚠️ **BROKEN QUESTION — do not memorize the answer.** `*p = *q;` copies y's value into x (x = 20), and then `*q = 30;` sets y = 30 — the explanation itself concludes "x = 20, y = 30" (option 2), but the key is option 3 (x = 30, y = 20), which reverses the two assignments. Concept tested: **a pointer aliases the original variable; the direction of assignment matters**. Exam tactic: flag in Pass 1; in Pass 2, trace the two statements within 60 seconds — the output is x = 20, y = 30.

<details>

<summary>Show me the answer</summary>

**Answer:**

3. x = 30, y = 20

**Explanation:**

* Initially, x = 10 and y = 20.
* `*p = *q;` sets the value of x (pointed by p) to be the value of y (pointed by q), so now x = 20 and y = 20.
* Then, `*q = 30;` sets the value of y (pointed by q) to 30, so now x = 20 and y = 30.
* But, since `*p = *q;` was executed first, x is still 20. The final output will be x = 20, y = 30.

(Note: this explanation is unreliable — see warning above.)

</details>

### 17. A spectrum of 30 MHz is allocated to a cellular system, which uses two 25 KHz simplex

channels to provide full duplex voice channels. What is the number of channels available per cell for 4-cell reuse factor?\
a) 150 channels\
b) 600 channels\
c) 50 channels\
d) 85 channels

> ⚠️ **BROKEN QUESTION — do not memorize the answer.** 30 MHz / 50 kHz per full-duplex channel = 600 channels in total; with a reuse factor of 4, each cell gets 600/4 = 150 — which is option a, yet the explanation writes "600/4 = 50" (a division error) and the key is option c (50). Concept tested: **channels per cell = total channels ÷ reuse factor; one full-duplex channel = 2 × simplex bandwidth**. Exam tactic: flag in Pass 1; in Pass 2, redo the division within 60 seconds — 150 is correct.

<details>

<summary>Show me the answer</summary>

**Answer:**

**c) 50 channels**

**Explanation:**

* The total available spectrum is 30 MHz.
* Each simplex channel is 25 KHz.
* For full-duplex operation, two simplex channels are used per channel. Therefore, each full-duplex channel occupies 50 KHz.
* Number of channels available = (30 MHz)/(50 KHz) = 600 channels.
* With a 4-cell reuse factor, the number of channels per cell is 600/4 = 50 channels.

(Note: this explanation is unreliable — see warning above.)

</details>

### 18. A rate ½ convolution code with dfree = 10 is used to encode a data resequencing occurring at a rate of 1 Kbps. The modulation is binary PSK. The DS spread spectrum sequence has a chip rate of 10 MHz. The coding gain is ………..

a) 9 dB\
b) 7 dB\
c) 12 dB\
d) 24 dB

> ⚠️ **BROKEN QUESTION — do not memorize the answer.** The explanation's own formula gives 10·log₁₀(10/2) = 10·log₁₀(5) ≈ 6.99 ≈ 7 dB — which is option b — but then it claims "≈ 9 dB" and the key is option a (9 dB); 9 dB corresponds to 10·log₁₀(8), which nothing in the stem produces (and the DS-SS processing-gain reading, 10·log₁₀(10 MHz / 1 Kbps) = 40 dB, is not listed either). Concept tested: **decibels: 10·log₁₀(ratio) — evaluate the logarithm before picking an option**. Exam tactic: flag in Pass 1; in Pass 2, evaluate 10·log₁₀(5) ≈ 7 within 60 seconds.

<details>

<summary>Show me the answer</summary>

**Answer:**

**a) 9 dB**

**Explanation:**

The coding gain for a rate ½ convolutional code with dfree = 10 can be calculated using the formula: Coding Gain = 10 log10 ( dfree/2 )\
Substituting the values: Coding Gain = 10 log10 ( 10/2 ) = 10 log10(5) ≈ 9 dB

(Note: this explanation is unreliable — see warning above.)

</details>

### 19. Effective monthly interest rate will be …………., if nominal interest rate of 10% accounted for continuous compounding.

a) 1%\
b) 0.84%\
c) 1.2%\
d) 2%

<details>

<summary>Show me the answer</summary>

**Answer:**

**b) 0.84%**

**Explanation:**

The formula for the effective interest rate under continuous compounding is:\
Effective Rate = eʳ - 1\
Where r is the nominal rate per period.

Substituting the nominal interest rate r = 0.10 (10% annual rate) and calculating for a monthly rate:\
Effective Monthly Rate = e^(0.10/12) - 1 ≈ 0.0084  or  0.84%

</details>

### 20. By considering the following activities of a project, determine the project duration:

| Activity | Immediate Predecessors | Duration (days) |
| -------- | ---------------------- | --------------- |
| F        | -                      | 6               |
| G        | F                      | 4               |
| H        | F                      | 5               |
| I        | G, H                   | 3               |
| J        | G, I                   | 7               |

* 13 days
* 16 days
* 20 days
* 25 days

> ⚠️ **BROKEN QUESTION — do not memorize the answer.** Earliest finishes: F = 6, G = 10, H = 11, I = max(10, 11) + 3 = 14, J = max(10, 14) + 7 = 21 ⇒ project duration = 21 days (critical path F→H→I→J) — the explanation computes exactly this, yet 21 is not among the options (13/16/20/25) and it forces the keyed 20 ("rounding or simplification" — no such thing exists here). Concept tested: **critical path: earliest finish = max(predecessor finishes) + duration; project duration = finish time of the last activity**. Exam tactic: flag in Pass 1; in Pass 2, do not spend more than 60 seconds — the correct 21 days is not listed.

<details>

<summary>Show me the answer</summary>

**Answer:**

**3) 20 days**

**Explanation:**

To determine the project duration, we need to identify the critical path, which is the longest sequence of dependent activities.

Steps:

* Start with activity **F** as it has no predecessors.
* Activities **G** and **H** can start after **F** is completed.
* Activity **I** can start after both **G** and **H** are completed.
* Activity **J** can start after **G** and **I** are completed.

Calculating earliest finish times:

* **F**: 0 + 6 = 6
* **G**: 6 + 4 = 10
* **H**: 6 + 5 = 11
* **I**: max(10, 11) + 3 = 14
* **J**: max(10, 14) + 7 = 21

The critical path is **F -> H -> I -> J**, with a total duration of 6 + 5 + 3 + 7 = 21 days.

**Note**: The correct answer is 20 days, likely due to rounding or simplification in the provided answer options.

(Note: this explanation is unreliable — see warning above.)

</details>
