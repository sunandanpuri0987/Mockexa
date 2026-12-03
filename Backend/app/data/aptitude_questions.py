from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class AptitudeQuestion:
    id: str
    prompt: str
    category: str
    difficulty: int
    options: tuple[str, str, str, str]
    correct_index: int
    explanation: str

    def public_dict(self) -> dict:
        return {
            "id": self.id,
            "prompt": self.prompt,
            "category": self.category,
            "difficulty": self.difficulty,
            "options": list(self.options),
        }


QUESTIONS = (
    # Quantitative Aptitude
    AptitudeQuestion("quant-percent", "What is 15% of 240?", "Quantitative Aptitude", 1, ("24", "30", "36", "40"), 2, "15% of 240 = 0.15 × 240 = 36."),
    AptitudeQuestion("quant-ratio", "The ratio of two numbers is 3:5 and their sum is 64. What is the smaller number?", "Quantitative Aptitude", 2, ("18", "24", "32", "40"), 1, "There are 8 ratio parts. Each part is 64 ÷ 8 = 8, so the smaller number is 3 × 8 = 24."),
    AptitudeQuestion("quant-interest", "Find the simple interest on ₹5,000 at 8% per annum for 2 years.", "Quantitative Aptitude", 2, ("₹400", "₹600", "₹800", "₹1,000"), 2, "Simple interest = PRT/100 = 5000 × 8 × 2 / 100 = ₹800."),
    AptitudeQuestion("quant-average", "What is the average of 12, 15, 18, 21 and 24?", "Quantitative Aptitude", 1, ("16", "17", "18", "19"), 2, "Their sum is 90 and 90 ÷ 5 = 18."),
    AptitudeQuestion("quant-speed", "A car covers 180 km in 3 hours at a constant speed. What is its speed?", "Quantitative Aptitude", 1, ("45 km/h", "50 km/h", "60 km/h", "90 km/h"), 2, "Speed = distance ÷ time = 180 ÷ 3 = 60 km/h."),
    AptitudeQuestion("quant-work", "A can complete a job in 12 days and B in 18 days. Working together, how long will they take?", "Quantitative Aptitude", 3, ("6 days", "7.2 days", "8 days", "15 days"), 1, "Combined rate = 1/12 + 1/18 = 5/36 job/day, so time = 36/5 = 7.2 days."),
    AptitudeQuestion("quant-discount", "An item marked at ₹800 is sold at a 10% discount. What is the selling price?", "Quantitative Aptitude", 1, ("₹700", "₹720", "₹740", "₹780"), 1, "The discount is ₹80, so the selling price is ₹800 − ₹80 = ₹720."),
    AptitudeQuestion("quant-compound", "What is the amount on ₹10,000 compounded annually at 10% for 2 years?", "Quantitative Aptitude", 2, ("₹11,000", "₹11,200", "₹12,000", "₹12,100"), 3, "Amount = 10000 × 1.1² = ₹12,100."),
    AptitudeQuestion("quant-train", "A train moving at 72 km/h crosses a pole in 10 seconds. What is the train's length?", "Quantitative Aptitude", 3, ("100 m", "150 m", "200 m", "720 m"), 2, "72 km/h = 20 m/s. Distance in 10 seconds = 20 × 10 = 200 m."),
    AptitudeQuestion("quant-probability", "What is the probability of rolling a number greater than 4 on a fair six-sided die?", "Quantitative Aptitude", 2, ("1/6", "1/3", "1/2", "2/3"), 1, "The favourable outcomes are 5 and 6: 2/6 = 1/3."),

    # Logical Reasoning
    AptitudeQuestion("logic-sequence", "Find the next number: 2, 6, 12, 20, 30, ?", "Logical Reasoning", 2, ("36", "40", "42", "44"), 2, "The terms are n(n+1): 1×2, 2×3, …, 5×6. The next is 6×7 = 42."),
    AptitudeQuestion("logic-odd", "Which number does not belong: 16, 25, 36, 49, 63?", "Logical Reasoning", 1, ("25", "36", "49", "63"), 3, "16, 25, 36 and 49 are consecutive perfect squares; 63 is not a perfect square."),
    AptitudeQuestion("logic-code", "If CAT is coded as DBU by shifting every letter forward once, how is DOG coded?", "Logical Reasoning", 1, ("EPH", "EPG", "FPH", "EOH"), 0, "D→E, O→P and G→H, giving EPH."),
    AptitudeQuestion("logic-direction", "Riya walks 4 km north and then 3 km east. In which direction is she from her starting point?", "Logical Reasoning", 1, ("North-west", "North-east", "South-east", "East"), 1, "She is both north and east of the start, so the direction is north-east."),
    AptitudeQuestion("logic-syllogism", "All developers are logical. Some logical people are creative. Which conclusion must follow?", "Logical Reasoning", 3, ("All creative people are developers", "Some developers are creative", "No developer is creative", "No definite relation between developers and creative people"), 3, "The two groups may overlap, but the statements do not force any developer to be creative."),
    AptitudeQuestion("logic-ranking", "In a class of 40 students, Aman is 12th from the top. What is his rank from the bottom?", "Logical Reasoning", 2, ("27th", "28th", "29th", "30th"), 2, "Bottom rank = total − top rank + 1 = 40 − 12 + 1 = 29."),
    AptitudeQuestion("logic-pairs", "Find the next pair: AZ, BY, CX, ?", "Logical Reasoning", 2, ("DV", "DW", "DX", "EV"), 1, "The first letter moves forward A, B, C, D while the second moves backward Z, Y, X, W."),
    AptitudeQuestion("logic-family", "Maya is Ravi's mother. Ravi is Neha's brother. How is Maya related to Neha?", "Logical Reasoning", 1, ("Sister", "Aunt", "Mother", "Grandmother"), 2, "Ravi and Neha are siblings, so Ravi's mother Maya is also Neha's mother."),
    AptitudeQuestion("logic-day", "If today is Monday, what day will it be after 45 days?", "Logical Reasoning", 2, ("Tuesday", "Wednesday", "Thursday", "Friday"), 2, "45 leaves a remainder of 3 when divided by 7; three days after Monday is Thursday."),
    AptitudeQuestion("logic-order", "P is taller than Q. Q is taller than R. S is taller than P. Who is the tallest?", "Logical Reasoning", 1, ("P", "Q", "R", "S"), 3, "The order is S > P > Q > R, so S is tallest."),

    # Verbal Ability
    AptitudeQuestion("verbal-synonym", "Choose the closest synonym of ‘concise’.", "Verbal Ability", 1, ("Brief", "Unclear", "Detailed", "Repetitive"), 0, "Concise means brief while still expressing the necessary information."),
    AptitudeQuestion("verbal-antonym", "Choose the antonym of ‘scarce’.", "Verbal Ability", 1, ("Rare", "Limited", "Abundant", "Costly"), 2, "Scarce means insufficient or rare; abundant means plentiful."),
    AptitudeQuestion("verbal-grammar", "Choose the grammatically correct sentence.", "Verbal Ability", 2, ("Neither of the answers are correct.", "Neither of the answers is correct.", "Neither answers is correct.", "Neither of answer are correct."), 1, "‘Neither’ is singular here, so it takes the singular verb ‘is’."),
    AptitudeQuestion("verbal-analogy", "Book is to reading as song is to ____.", "Verbal Ability", 1, ("Writing", "Listening", "Drawing", "Speaking"), 1, "A book is read; a song is listened to."),
    AptitudeQuestion("verbal-fill", "____ the task was difficult, the team completed it on time.", "Verbal Ability", 2, ("Because", "Although", "Unless", "Therefore"), 1, "‘Although’ correctly introduces a contrast between difficulty and timely completion."),
    AptitudeQuestion("verbal-error", "Identify the incorrect part: ‘Each of the players have submitted their form.’", "Verbal Ability", 2, ("Each of", "the players", "have submitted", "their form"), 2, "The subject ‘Each’ is singular, so ‘have submitted’ should be ‘has submitted’."),
    AptitudeQuestion("verbal-spelling", "Choose the correctly spelled word.", "Verbal Ability", 1, ("Accomodation", "Accommodation", "Acommodation", "Accommadation"), 1, "‘Accommodation’ has two c's and two m's."),
    AptitudeQuestion("verbal-passive", "Choose the correct passive form of: ‘The committee approved the proposal.’", "Verbal Ability", 2, ("The proposal approved the committee.", "The proposal was approved by the committee.", "The committee was approved by the proposal.", "The proposal has approving by the committee."), 1, "The object becomes the subject: ‘The proposal was approved by the committee.’"),
    AptitudeQuestion("verbal-idiom", "What does ‘once in a blue moon’ mean?", "Verbal Ability", 1, ("At night", "Very rarely", "Without warning", "At the right time"), 1, "The idiom means that something happens very rarely."),
    AptitudeQuestion("verbal-order", "Choose the most logical order: P: It began to rain. Q: We opened our umbrellas. R: Dark clouds gathered. S: We continued walking.", "Verbal Ability", 2, ("R-P-Q-S", "P-R-S-Q", "Q-P-R-S", "R-Q-P-S"), 0, "Clouds gather first, rain begins, umbrellas are opened, and then walking continues: R-P-Q-S."),

    # Data Interpretation
    AptitudeQuestion("di-sales-total", "Quarterly sales (₹ lakh) were Q1=20, Q2=25, Q3=30, Q4=35. What were total annual sales?", "Data Interpretation", 1, ("₹100 lakh", "₹105 lakh", "₹110 lakh", "₹115 lakh"), 2, "20 + 25 + 30 + 35 = ₹110 lakh."),
    AptitudeQuestion("di-sales-growth", "Sales increased from 200 units to 250 units. What was the percentage increase?", "Data Interpretation", 2, ("20%", "25%", "40%", "50%"), 1, "Increase = 50. Percentage increase = 50/200 × 100 = 25%."),
    AptitudeQuestion("di-students", "A survey has 120 engineering, 80 commerce and 50 arts students. What percentage are engineering students?", "Data Interpretation", 2, ("40%", "48%", "50%", "60%"), 1, "Total = 250. Engineering share = 120/250 × 100 = 48%."),
    AptitudeQuestion("di-profit", "A company's revenue is ₹8 lakh and expenditure is ₹6.4 lakh. Profit is what percentage of expenditure?", "Data Interpretation", 3, ("20%", "25%", "32%", "40%"), 1, "Profit = 1.6 lakh. As a percentage of expenditure: 1.6/6.4 × 100 = 25%."),
    AptitudeQuestion("di-average-output", "A factory produced 80, 100, 120 and 140 units over four days. What was the average daily output?", "Data Interpretation", 1, ("100", "105", "110", "115"), 2, "Total output is 440; 440 ÷ 4 = 110 units."),
    AptitudeQuestion("di-pie", "In a budget, rent is 30%, food 25%, travel 15% and savings 20%. What percentage remains for other expenses?", "Data Interpretation", 1, ("5%", "10%", "15%", "20%"), 1, "Listed shares total 90%, leaving 10% for other expenses."),
    AptitudeQuestion("di-ratio", "A table shows Product A sold 150 units and Product B sold 250 units. What is the ratio A:B in simplest form?", "Data Interpretation", 1, ("2:3", "3:5", "5:3", "15:20"), 1, "150:250 simplifies by dividing both values by 50, giving 3:5."),
    AptitudeQuestion("di-median", "Monthly orders were 40, 55, 50, 65 and 45. What is the median?", "Data Interpretation", 2, ("45", "50", "51", "55"), 1, "Sorted values are 40, 45, 50, 55, 65; the middle value is 50."),
    AptitudeQuestion("di-change", "Website visits were 1,000 on Monday, 1,200 on Tuesday and 900 on Wednesday. By how many did visits fall from Tuesday to Wednesday?", "Data Interpretation", 1, ("100", "200", "300", "400"), 2, "The fall was 1,200 − 900 = 300 visits."),
    AptitudeQuestion("di-share", "A company has 80 employees in Engineering, 40 in Sales, 30 in Operations and 50 in Support. What share work in Support?", "Data Interpretation", 2, ("20%", "25%", "30%", "40%"), 1, "Total employees = 200. Support share = 50/200 × 100 = 25%."),
)

# Additional independently-authored items broaden the pool while keeping every
# answer deterministic and explainable without an external AI provider.
QUESTIONS += (
    # Quantitative Aptitude — extended set
    AptitudeQuestion("quant-profit", "An item costs ₹800 and sells for ₹920. What is the profit percentage?", "Quantitative Aptitude", 2, ("10%", "12%", "15%", "20%"), 2, "Profit is ₹120. Profit percentage = 120/800 × 100 = 15%."),
    AptitudeQuestion("quant-mixture", "A 25-litre mixture contains water and juice in the ratio 2:3. How many litres are water?", "Quantitative Aptitude", 2, ("5", "8", "10", "15"), 2, "Water is 2 of 5 equal parts: 25 × 2/5 = 10 litres."),
    AptitudeQuestion("quant-travel-time", "At a constant speed of 40 km/h, how long does a 120 km journey take?", "Quantitative Aptitude", 1, ("2 hours", "3 hours", "4 hours", "4.5 hours"), 1, "Time = distance ÷ speed = 120 ÷ 40 = 3 hours."),
    AptitudeQuestion("quant-pipes", "One pipe fills a tank in 6 hours and another in 8 hours. How long do they take together?", "Quantitative Aptitude", 3, ("2 hours", "3 hours", "24/7 hours", "7 hours"), 2, "Their combined hourly rate is 1/6 + 1/8 = 7/24, so time is 24/7 hours."),
    AptitudeQuestion("quant-required-score", "The average of five scores must be 68. If the first four total 260, what must the fifth score be?", "Quantitative Aptitude", 2, ("72", "76", "80", "84"), 2, "The required total is 5 × 68 = 340, so the fifth score is 340 − 260 = 80."),
    AptitudeQuestion("quant-ages", "Two ages are in the ratio 4:5 and their sum is 45. What is the younger age?", "Quantitative Aptitude", 2, ("18", "20", "24", "25"), 1, "Nine ratio parts equal 45, so each part is 5 and the younger age is 4 × 5 = 20."),
    AptitudeQuestion("quant-arrangements", "In how many different orders can five distinct books be arranged on a shelf?", "Quantitative Aptitude", 2, ("25", "60", "120", "625"), 2, "Five distinct objects can be arranged in 5! = 120 orders."),
    AptitudeQuestion("quant-two-heads", "Two fair coins are tossed. What is the probability of getting two heads?", "Quantitative Aptitude", 1, ("1/2", "1/4", "1/3", "3/4"), 1, "The four equally likely outcomes are HH, HT, TH and TT; only HH qualifies, so the probability is 1/4."),
    AptitudeQuestion("quant-remainder", "What is the remainder when 2¹⁰ is divided by 7?", "Quantitative Aptitude", 3, ("1", "2", "3", "4"), 1, "Powers of 2 modulo 7 repeat 2, 4, 1. Since 10 leaves remainder 1 on division by 3, 2¹⁰ has remainder 2."),
    AptitudeQuestion("quant-efficiency", "A finishes a job in 10 days. B is 50% more efficient than A. How many days would B take alone?", "Quantitative Aptitude", 3, ("5", "6", "6⅔", "7½"), 2, "B works at 1.5 times A's rate, so B's time is 10/1.5 = 6⅔ days."),

    # Logical Reasoning — extended set
    AptitudeQuestion("logic-geometric-series", "Find the next number: 3, 9, 27, 81, ?", "Logical Reasoning", 1, ("108", "162", "243", "324"), 2, "Each term is multiplied by 3, so 81 × 3 = 243."),
    AptitudeQuestion("logic-letter-gaps", "Find the next letter: B, E, I, N, ?", "Logical Reasoning", 3, ("S", "T", "U", "V"), 1, "The forward jumps are 3, 4 and 5 letters; the next jump is 6, taking N to T."),
    AptitudeQuestion("logic-analyst-syllogism", "All analysts are graduates. No graduate is a minor. Which conclusion must follow?", "Logical Reasoning", 2, ("Some analysts are minors", "No analyst is a minor", "All graduates are analysts", "Some minors are graduates"), 1, "Analysts are within the graduate set, which has no overlap with minors; therefore no analyst is a minor."),
    AptitudeQuestion("logic-seating", "A sits immediately left of B, and C sits immediately right of B. Who sits in the middle?", "Logical Reasoning", 1, ("A", "B", "C", "Cannot be determined"), 1, "The only order is A–B–C, so B is in the middle."),
    AptitudeQuestion("logic-clock", "What is the smaller angle between the clock hands at 3:30?", "Logical Reasoning", 3, ("60°", "75°", "90°", "105°"), 1, "At 3:30 the minute hand is at 180° and the hour hand at 105°, giving a 75° difference."),
    AptitudeQuestion("logic-aunt", "P is Q's sister, and Q is R's father. How is P related to R?", "Logical Reasoning", 1, ("Mother", "Sister", "Aunt", "Grandmother"), 2, "P is the sister of R's father, so P is R's aunt."),
    AptitudeQuestion("logic-reverse-code", "In a code, every word is written in reverse. How is TRAIN coded?", "Logical Reasoning", 1, ("NIART", "NIRAT", "TRIAN", "RAINT"), 0, "Reversing the letter order in TRAIN gives NIART."),
    AptitudeQuestion("logic-painted-cube", "A cube is painted on all faces and cut into 27 equal smaller cubes. How many small cubes have exactly three painted faces?", "Logical Reasoning", 3, ("4", "6", "8", "12"), 2, "Only the eight corner cubes have exactly three outer, painted faces."),
    AptitudeQuestion("logic-calendar", "If today is Friday, what day will it be after 100 days?", "Logical Reasoning", 2, ("Saturday", "Sunday", "Monday", "Tuesday"), 1, "100 leaves remainder 2 when divided by 7; two days after Friday is Sunday."),
    AptitudeQuestion("logic-race-order", "K finishes before L but after M. N finishes after L. Who finishes first?", "Logical Reasoning", 1, ("K", "L", "M", "N"), 2, "The order is M, K, L, N, so M finishes first."),

    # Verbal Ability — extended set
    AptitudeQuestion("verbal-synonym-pragmatic", "Choose the closest synonym of ‘pragmatic’.", "Verbal Ability", 2, ("Idealistic", "Practical", "Careless", "Secretive"), 1, "Pragmatic means dealing with problems in a practical, realistic way."),
    AptitudeQuestion("verbal-antonym-expand", "Choose the antonym of ‘expand’.", "Verbal Ability", 1, ("Increase", "Explain", "Contract", "Extend"), 2, "To contract is to become smaller, the opposite of expand."),
    AptitudeQuestion("verbal-subject-verb", "Which sentence has correct subject–verb agreement?", "Verbal Ability", 2, ("The list of items are on the desk.", "The list of items is on the desk.", "The list of item are on the desk.", "The lists of items is on the desk."), 1, "The subject is the singular noun ‘list’, so it takes ‘is’."),
    AptitudeQuestion("verbal-analogy-surgeon", "Surgeon is to scalpel as carpenter is to ____.", "Verbal Ability", 1, ("Wood", "Hammer", "House", "Measure"), 1, "A scalpel is a surgeon's tool; a hammer is a carpenter's tool."),
    AptitudeQuestion("verbal-conjunction", "The deployment was delayed ____ a critical test had failed.", "Verbal Ability", 1, ("because", "although", "unless", "despite"), 0, "‘Because’ correctly introduces the reason for the delay."),
    AptitudeQuestion("verbal-parallel", "Choose the sentence with correct parallel structure.", "Verbal Ability", 3, ("She likes coding, to read, and hiking.", "She likes to code, reading, and to hike.", "She likes coding, reading, and hiking.", "She likes code, to read, and hikes."), 2, "All three activities use the same gerund form: coding, reading and hiking."),
    AptitudeQuestion("verbal-one-word", "A person who can use both hands equally well is called ____.", "Verbal Ability", 2, ("Ambiguous", "Ambivalent", "Ambidextrous", "Anonymous"), 2, "Ambidextrous means able to use the right and left hands equally well."),
    AptitudeQuestion("verbal-idiom-ball", "What does ‘the ball is in your court’ mean?", "Verbal Ability", 1, ("You have lost", "It is your turn to act", "The task is impossible", "The decision is final"), 1, "The idiom means the responsibility for the next action or decision is yours."),
    AptitudeQuestion("verbal-redundancy", "Choose the most concise sentence.", "Verbal Ability", 2, ("We collaborated together on the project.", "We collaborated on the project.", "We jointly collaborated together on the project.", "Together we collaborated jointly on the project."), 1, "‘Collaborated’ already implies working together, so the extra words are redundant."),
    AptitudeQuestion("verbal-inference", "Statement: Every shortlisted applicant completed the coding test. Mira was shortlisted. What follows?", "Verbal Ability", 2, ("Mira passed the coding test.", "Mira completed the coding test.", "Mira received an offer.", "Mira scored the highest."), 1, "The statement guarantees completion, but it says nothing about score, passing or an offer."),

    # Data Interpretation — extended set
    AptitudeQuestion("di-revenue-growth", "Revenue rose from ₹40 lakh in 2024 to ₹50 lakh in 2025. What was the percentage growth?", "Data Interpretation", 2, ("10%", "20%", "25%", "40%"), 2, "The increase is ₹10 lakh; 10/40 × 100 = 25%."),
    AptitudeQuestion("di-market-share", "A market has sales of 2,000 units. Company A sold 600 units. What is A's market share?", "Data Interpretation", 1, ("20%", "25%", "30%", "40%"), 2, "Market share = 600/2000 × 100 = 30%."),
    AptitudeQuestion("di-weighted-average", "A class has 20 students averaging 70 and 30 students averaging 80. What is the combined average?", "Data Interpretation", 3, ("74", "75", "76", "77"), 2, "Combined average = (20×70 + 30×80)/50 = 3800/50 = 76."),
    AptitudeQuestion("di-target-gap", "A team completed 420 of its 500-task target. How many more tasks are needed to reach the target?", "Data Interpretation", 1, ("60", "70", "80", "90"), 2, "The remaining gap is 500 − 420 = 80 tasks."),
    AptitudeQuestion("di-conversion", "A website had 4,000 visitors and 160 purchases. What was the purchase conversion rate?", "Data Interpretation", 2, ("2%", "4%", "6%", "8%"), 1, "Conversion rate = 160/4000 × 100 = 4%."),
    AptitudeQuestion("di-budget-angle", "Training receives 20% of a department budget. What angle represents it in a pie chart?", "Data Interpretation", 2, ("36°", "54°", "72°", "90°"), 2, "Twenty percent of 360° is 0.20 × 360° = 72°."),
    AptitudeQuestion("di-range", "Daily support tickets were 18, 25, 21, 30 and 16. What is the range?", "Data Interpretation", 1, ("9", "12", "14", "16"), 2, "Range = maximum − minimum = 30 − 16 = 14."),
    AptitudeQuestion("di-productivity", "Output increased from 120 to 150 units while hours stayed constant. By what percentage did productivity increase?", "Data Interpretation", 2, ("20%", "25%", "30%", "35%"), 1, "The increase is 30 units; 30/120 × 100 = 25%."),
    AptitudeQuestion("di-department-ratio", "A company has 45 engineers, 30 designers and 15 managers. What is the ratio of engineers to all employees?", "Data Interpretation", 2, ("1:2", "2:3", "3:5", "5:9"), 0, "There are 90 employees in total, so 45:90 simplifies to 1:2."),
    AptitudeQuestion("di-compound-chart", "Monthly users were 1,000 in January, 1,100 in February and 1,210 in March. What was the percentage growth from February to March?", "Data Interpretation", 3, ("9%", "10%", "11%", "21%"), 1, "The increase is 110; 110/1100 × 100 = 10%."),
)

CATEGORIES = tuple(sorted({question.category for question in QUESTIONS}))
