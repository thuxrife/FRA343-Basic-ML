# FRA343 Basic ML — Extracted Slides (Pages 1–113 of 177)

> Source: `class-slide/FRA343_BasicML -Student.pdf`

## Page 001 — Basic Machine Learning

Basic
Machine Learning
FRA343
ASST.PROF. PAISIT KHANARSA, PHD
INSTITUTE OF FIELD ROBOTICS (FIBO)
KING MONGKUT'S UNIVERSITY OF TECHNOLOGY THONBURI (KMUTT)
1

---

## Page 002 — Outlines

Outlines
• Basic Probabilities
• Basic Data Representation in Machine Learning Process
• Descriptive Analysis
• Basic Data Visualization
• Regression
• Classification
2

---

## Page 003 — Basic Probabilities

Basic Probabilities
3

---

## Page 004 — Understand the relationship between sample statistics and the population
*[Contains 1 embedded image(s)/diagram(s)]*

Understand the relationship between sample statistics and the population
●   Population parameter: a number that describe something about the population
●  Sample statistic: an estimate of the number computed on a sample
4

---

## Page 005 — Random Variable
*[Contains 2 embedded image(s)/diagram(s)]*

Random Variable
A random variable is a function from the outcome of a random event to a number.
Domain:                                    Range:                             Random
Variable
Sample Space: all possible                                            Numbers*     outcomes for some random event
A fair coin can land either heads (𝐻) or
tails (𝑇). With these possible outcomes,
we can define a random variable 𝑋:
5

---

## Page 006 — Random Variable

Random Variable
A random variable is a function from the outcome of a random event to a number.
Domain:                                    Range:                              Random
Variable
Sample Space: all possible                                             Numbers*       outcomes for some random event
Important Notation:
●  Random variables are typically denoted using uppercase letters (e.g., X, Y, Z)
●  Regular variables are typically denoted using lowercase letters (e.g., x, y, z)
6

---

## Page 007 — Example: Sampling DS Students
*[Contains 5 embedded image(s)/diagram(s)]*

Example: Sampling DS Students
Suppose we draw a simple random sample s of size 3 from the following population:
Population: all 100 students
Blue: data science students
Draw several random samples:
s                         s                          s                        s
Y(s) = 1             Y(s) = 2            Y(s) = 0           Y(s) = 2
We can define the random variable Y as the number of data science students in our sample.
●  Domain (input): all possible samples of size 3
●  Range (output): {0, 1, 2, 3}                                                                                                                         7

---

## Page 008 — Math with Random Variables

Math with Random Variables
We often use random variables in mathematical expressions.
Example:
Suppose we sample 3 students at random from lecture.
●   Let X1 , X2 , and X3 be the midterm grade for each of the three students
●  We can create a new random variable Y:
Y = (X1 + X2 + X3)/3
Questions
●  What can we say about the distribution of Y?
●  How does it depend on the distribution of X1 , X2 , and X3?
● … also, what is a distribution?
8

---

## Page 009 — Distribution

Distribution
For any random variable, we need to be able to specify two things:
●  Possible values: the set of values the random variable can take
●   Probabilities: the chance that the random variable will take each possible value.
○  Each probability should be a real-number between 0 and 1 (inclusive)
○  The total probability of all possible values must be 1.
9

---

## Page 010 — Discrete Distribution
*[Contains 2 embedded image(s)/diagram(s)]*

Discrete Distribution
We can often do this using aAssuming that X is discrete, i.e., has
a finite number of possible values:                 probability distribution table. In the
coin toss example, the probability
distribution table of 𝑋:
The probability that random
variable X takes on the value x .   x            P(X = x)
0              1/2
Probabilities must                                    1              1/2
sum to 1.
10

---

## Page 011 — Distribution

Distribution
A distribution fully defines a random variable. If you know the distribution of a random
variable you can:
●  Can compute properties of the random variables and derived variables
●  Can simulate the random variables
np.random.choice or df.sample or scipy.stats.<dist>.rvs(...)
We often don’t know the (true) distribution and instead compute an empirical distribution:
Example: Flip a coin 3 times {H, H, T}.
●  What is the probability the coin will land heads?
○   Empirical estimate = ⅔
○  True probability might be 0.5
●  What happens if we flip the coin twice {H, H}?
○  What is the empirical probability of heads?
11

---

## Page 012 — Probability = Area
*[Contains 2 embedded image(s)/diagram(s)]*

Probability = Area
Distribution of discrete                      Distribution of continuous
bars      random variable X                     random variable Y
or        width
unit                                                                                                                                                                                                                                probability)                                                                                                                            Density     Density   if
(not
Prob.
The area of the red bars is             The red area under the curve is
P(7 <= X <= 9).                         P(6.8 <= Y <= 9.5).
The total area of the bars/under the density curve is 1.
Continuous random variables are more complex (probability density function)
12

---

## Page 013 — Understanding Random Variables
*[Contains 2 embedded image(s)/diagram(s)]*

Understanding Random Variables
Compute the following probabilities for the random variable X:
1. P(X = 4) =
2. P(X < 6) =
3. P(X ≤ 6) =
4. P(X = 7) =
5. P(X ≤ 8) =
13

---

## Page 014 — Understanding Random Variables
*[Contains 2 embedded image(s)/diagram(s)]*

Understanding Random Variables
Compute the following probabilities for the random variable X:
1. P(X = 4) =  0.2
2. P(X < 6) =  0.1 + 0.2 = 0.3
3. P(X ≤ 6) =  0.1 + 0.2 + 0.4 = 0.7
4. P(X = 7) = 0
5. P(X ≤ 8) =  1
14

---

## Page 015 — Common Distributions: Bernoulli(p)
*[Contains 2 embedded image(s)/diagram(s)]*

Common Distributions: Bernoulli(p)
Binary random variable that takes on two values 0 or 1.
The Bernoulli distribution is parameterized by p the probability P(X=1).
●  Probability Table:
Outcome   Probability                                                        Important Notation (~):
We use X ~ Bernoulli(p) to denote that
the random variable X has a Bernoulli
1         p                                                                distribution with parameter p.
0          1-p
15

---

## Page 016 — Common Distributions: Bernoulli(p)

Common Distributions: Bernoulli(p)
Binary random variable that takes on two values 0 or 1.
The Bernoulli distribution is parameterized by p the probability P(X=1).
●  Probability Table:
Outcome  Probability                                                        Important Notation (~):
We use X ~ Bernoulli(p) to denote that
the random variable X has a Bernoulli
1         p                                                               distribution with parameter p.
0          1-p
Exercise:
Supposes X ~ Bernoulli(p) what is the probability table describing the distribution of Y:
Answer:  Outcome      Probability   Y = 2X - 1
1            p
16                                             -1             1-p

---

## Page 017 — Other Common Distributions
*[Contains 1 embedded image(s)/diagram(s)]*

Other Common Distributions
Bernoulli(p)
●  Random Variable is 1 with probability p, and 0 with probability 1 - p.
●  AKA the “indicator” random variable.
Binomial(n, p)
●  Number of 1s in 'n' independent Bernoulli(p) trials. (more on this later)
Categorical(p1, …, pk) of values
●  Each value has a probability pᵢ, where the sum of all probabilities equals 1.
Uniform on the unit interval [0, 1] or [a,b]
●  Density is flat at 1 on [0, 1] and 0 elsewhere.
●  Density of x in [a,b] is 1/(b-a)
17

---

## Page 018 — Normal Distribution: Normal(𝜇, 𝜎2)
*[Contains 3 embedded image(s)/diagram(s)]*

Normal Distribution: Normal(𝜇, 𝜎2)
Probability Density Function
•  The mean (μ) determines the center of the distribution.
•  The standard deviation (σ) determines the spread of
the distribution.
18

---

## Page 019 — Descriptive Properties of Random Variables
*[Contains 3 embedded image(s)/diagram(s)]*

Descriptive Properties of Random Variables
There are several ways to describe a random variable:
Distribution Table                                                                        Histogram
Table of all               P(X = x)
samples s , X(s)
Definition (fully describes)           Random
Properties (summarizes)                                Variable X
The expectation and variance
of a random variable are
Expectation                                                                numerical summaries of X.
the “average value” of X
Variance           They are numbers and are not
the “spread” of X         random!
19

---

## Page 020 — Definition of Expectation
*[Contains 2 embedded image(s)/diagram(s)]*

Definition of Expectation
The expectation of a random variable X is the weighted average of the possible values of
X, where the weights are the probabilities of the values.
Two equivalent ways to apply the weights:
1.  One sample at a time:
More common (we  1.  One possible value at a time:
are usually given
the distribution, not
all possible
samples)
Expectation of random variable is a number, not a random variable!
●    It is a generalization of the average (same units as the random variable).                     20

---

## Page 021 — Example 1: Tossing a coin
*[Contains 3 embedded image(s)/diagram(s)]*

Example 1: Tossing a coin
A fair coin can land either heads (𝐻) or tails (𝑇), each with probability 0.5. With these
possible outcomes, we can define a random variable 𝑋:
The expectation of X does
Note, E[X] = 0.5 is not a possible value of                                                        not need to be a possible
value of X.   X! It is an average.
21

---

## Page 022 — Example 2
*[Contains 4 embedded image(s)/diagram(s)]*

Example 2
Consider the random variable X we defined earlier.
Note, E[X] = 5.9 is not a possible value of X!
It is an average.
The expectation of X does
not need to be a possible
value of X.
22

---

## Page 023 — Definition of Variance
*[Contains 2 embedded image(s)/diagram(s)]*

Definition of Variance
Variance is the expected squared deviation from the expectation of X.
●  The units of the variance are the square of the units of X.
●  To get back to the right scale, use the standard deviation of X:
Variance and SD return number, not random variables!
●  Describes the variability of a random variable.
●  Variance is the expected squared error between the random variable and its
expected value
23

---

## Page 024 — Variance: Alternate Calculation
*[Contains 4 embedded image(s)/diagram(s)]*

Variance: Alternate Calculation
There’s a more convenient form of variance:
●  Called the “computation formula” for variance
●  Proof – You can derive by yourself
●  Useful in Mean Squared Error calculations
○    If X is centered (i.e. E[X] = 0), then E[X2] = Var(X)
●  When computing variance by hand, often used instead of definition.
How do we calculate      ?
is just another random variable.
We can calculate its expectation as
24

---

## Page 025 — Example: Expectation and Variance of a Single Die Roll
*[Contains 5 embedded image(s)/diagram(s)]*

Example: Expectation and Variance of a Single Die Roll
Let X be the outcome of a single die roll.
X is a random variable.
1. What is the expectation, E[X]?
(definitions/properties)
2. What is the variance, Var(X)?
25

---

## Page 026 — Example: Expectation and Variance of a Single Die Roll
*[Contains 14 embedded image(s)/diagram(s)]*

Example: Expectation and Variance of a Single Die Roll
Let X be the outcome of a single die roll.
X is a random variable.
1. What is the expectation, E[X]?
(definitions/properties)
2. What is the variance, Var(X)?
= 91/6
26

---

## Page 027 — Functions of Multiple Random Variables
*[Contains 5 embedded image(s)/diagram(s)]*

Functions of Multiple Random Variables
A function of a random variable is also a random variable!
(Expectation and Var are operators → turn random variables into constants)
If you create multiple random variables based on your sample…
…then functions of those random variables are also random variables.
For instance, if                 are random variables, then so are all of these:
Many functions of RVs that we care
about (counts, means) involve sums
of RVs, so we expand on properties of
sums of RVs.
27

---

## Page 028 — Properties of Expectation [3/3]
*[Contains 4 embedded image(s)/diagram(s)]*

Properties of Expectation [3/3]
Recall definitions of expectation:
Properties:
1. Expectation is linear.
2. Expectation is linear in sums of RVs,
for any relationship between X and Y.
3. If g is a non-linear function, then in general                                        .
28

---

## Page 029 — Practice: Derive the alternative variance definition:
*[Contains 4 embedded image(s)/diagram(s)]*

Practice: Derive the alternative variance definition:
Original Definition:                            Computational Definition:
Property 1:                           Property 2:
Useful Properties:
29

---

## Page 030 — Practice: Derive the alternative variance definition:

Practice: Derive the alternative variance definition:
30

---

## Page 031 — Properties of Variance [1/2]
*[Contains 3 embedded image(s)/diagram(s)]*

Properties of Variance [1/2]
Recall definition of variance:
Properties:
1. Variance is non-linear:
Shifting doesn’t change variance, scaling does
32

---

## Page 032 — Properties of Variance [2/2]
*[Contains 4 embedded image(s)/diagram(s)]*

Properties of Variance [2/2]
Recall definition of variance:
Properties:
1. Variance is non-linear:
Shifting doesn’t change variance, scaling does
2. Variance of sums of RVs is affected by the (in)dependence of the RVs:
Covariance of X and Y (next slide).
If X, Y independent,
then Cov(X, Y) = 0.                33

---

## Page 033 — Covariance and Correlation: The Basics
*[Contains 4 embedded image(s)/diagram(s)]*

Covariance and Correlation: The Basics
Covariance is the expected product of deviations from expectation.
●  A generalization of variance. Note                                                                       .
●   Interpret by defining correlation (yes, that correlation!):
X in standard units
Correlation (and therefore covariance) measures a linear relationship between X and Y.
●    If X and Y are correlated, then knowing X tells you something about Y.
●  “X and Y are uncorrelated” is the same as “Correlation and covariance equal to 0”          34

---

## Page 034 — Equal vs. Identically Distributed vs. i.i.d.
*[Contains 2 embedded image(s)/diagram(s)]*

Equal vs. Identically Distributed vs. i.i.d.
Suppose that we have two random variables X and Y.
X and Y are equal if:
●   X(s) = Y(s) for every sample s.
●  We write X = Y.
X and Y are identically distributed if:
●  The distribution of X is the same as the distribution of Y
●  We say “X and Y are equal in distribution.”
●    If X = Y, then X and Y are identically distributed;
but the converse is not true (ex: Y = 7-X, X is a die)
X and Y are independent and identically distributed (i.i.d.) if:
●  X and Y are identically distributed, and
●  Knowing the outcome of X does not influence your belief
of the outcome of Y, and vice versa (“X and Y are independent.”)
i.i.d. RVs              35

---

## Page 035 — From Populations to Samples

From Populations to Samples
In practice, we often collect samples.
●  We don’t know the distribution of our population.
●  We’d like to use the distribution of your sample to estimate/infer properties of the
population.
The big assumption we make in modeling/inference:
Sample uniformly at            Population
random with          (Sampling Frame)
replacement
Sample
size n
36

---

## Page 036 — The Sample is a Set of i.i.d. Random Variables
*[Contains 3 embedded image(s)/diagram(s)]*

The Sample is a Set of i.i.d. Random Variables
Population         Sample uniformly
(Sampling Frame)          at random with
replacement                                                 Sample
size n
or
Each observation in our
df.sample(n,                    sample is a Random
replace=True)                                                                        Variable drawn i.i.d. from
[documentation]                                                                         our population distribution.
Population                                                    Sample                                                                          X1 , X2 , …, Xn
(really large N)                                                                   (n << N)
37              …   …

---

## Page 037 — The Sample is a Set of i.i.d. Random Variables
*[Contains 3 embedded image(s)/diagram(s)]*

The Sample is a Set of i.i.d. Random Variables
Population        Sample uniformly
(Sampling Frame)         at random with
replacement       Sample
size n
Sample Mean
or                                           A random variable!
Depends on our                                 df.sample(n,
randomly drawn sample!!                                replace=True)
[documentation]E[X]= 5.9                                                            np.mean(...) = 5.71
Population Mean
A number,
i.e., fixed value
Sample                                                                           X1 , X2 , …, Xn
38               …   …

---

## Page 038 — Sample Mean
*[Contains 7 embedded image(s)/diagram(s)]*

Sample Mean
Consider an i.i.d. sample X1 , X2 , …, Xn drawn from a population with mean 𝜇 and SD 𝜎.
Define the sample mean:
Variance/Standard Deviation: Expectation:
IID → Cov(Xi, Xj) = 0
Commonly referred to
as “Standard Error”
Distribution?                                                                                                     39                         is normally distributed by the Central Limit Theorem.

---

## Page 039 — Standard Error (SE)
*[Contains 1 embedded image(s)/diagram(s)]*

Standard Error (SE)
●  The standard error is the estimated standard deviation of an estimate.
○   e.g., The standard error of the estimated mean.
●     It can give us a sense of our uncertainty about the quantity of interest.
●     If you increase the sample size by a factor, the SE decreases by the square root of the factor.
●  SD vs. SE:
○  SD: Describes the variability within a single sample or population.
○  SE: Indicates the precision of an estimated parameter based on sample data.
40

---

## Page 040 — Central Limit Theorem
*[Contains 3 embedded image(s)/diagram(s)]*

Central Limit Theorem
Let          be independent and identically distributed (i.i.d.) random variables. Then, for n large, their
(sample) mean
is approximately normally distributed.
n = 800
n = 200
41

---

## Page 041 — Central Limit Theorem
*[Contains 3 embedded image(s)/diagram(s)]*

Central Limit Theorem
𝜇
No matter what population you are drawing from:
If an i.i.d. sample of size n is large,
the probability distribution of the sample mean
is roughly normal with mean 𝜇 and SD,              .
How large does n have to be for the normal approximation to be good?
●    If population is roughly symmetric and unimodal/uniform, could need as
few as n = 30.
If population is very skewed, you will need bigger n.
42

---

## Page 042 — Basic Data Representation in Machine Learning Process

Basic Data Representation
in Machine Learning
Process
43

---

## Page 043 — Data Matrix

Data Matrix
Data Representation
Example: Cosmic Dataset
name             id       align      eye          hair    gender    alive   appearances first_appear  publisher
𝑋1              𝑋2        𝑋3         𝑋4           𝑋5        𝑋6        𝑋7           𝑋8            𝑋9            𝑋10
Spider-Man (Peter  Secret    Good   Hazel Eyes  Brown Hair Male   Living     4043       Aug-62     marvel
𝐱1       Parker)                                                                Characters
Captain America    Public    Good   Blue Eyes   White Hair Male   Living     3360       Mar-41     marvel
𝐱2      (Steven Rogers)                                                        Characters
…        …     …     …       …     …     …      …       …      …
Natalia Romanova   Public    Good   Green Eyes  Red Hair   Female Living     1050        Apr-64      marvel
𝐱𝑛
(Earth-616)                                                            Characters
44

---

## Page 044 — Data Matrix

Data Matrix
Data Representation
Attributes, Variable, Features, Field,…
𝑋1    𝑋2         𝑋𝑑
𝑥11   𝑥12 ⋯  𝑥1𝑑   𝐱1
Entities, Instances,                      𝑥21   𝑥22 ⋯  𝑥2𝑑   𝐱2
Dataset 𝐷=                                     Examples, Records,                                 ⋮       ⋮   ⋱      ⋮
Points, Feature-vectors, ….
𝑥𝑛1   𝑥𝑛2 ⋯  𝑥𝑛𝑑   𝐱𝑛
𝐱𝑖denotes the ith row which is a d-tuple given as
𝐱𝑖= (𝑥𝑖1, 𝑥𝑖2, … , 𝑥𝑖𝑑)
𝑋𝑗denotes the jth column which is a n-tuple given as
𝑋𝑗= (𝑥1𝑗𝑗,𝑥2𝑗𝑗, … , 𝑥𝑛𝑗𝑗)
45

---

## Page 045 — Types of Data
*[Contains 1 embedded image(s)/diagram(s)]*

Types of Data
Data Representation
Quantitative Data                                      Qualitative Data
•  This data can be described using numbers.                     •  This data cannot be described using
•  Basic mathematical procedures are possible                numbers and basic mathematics.
on the set.                                                          •  This data is generally described using
natural categories and language.
46

---

## Page 046 — Attributes
*[Contains 17 embedded image(s)/diagram(s)]*

Attributes
Data Representation
Numeric Attributes - Quantitative                      Categorical Attributes
•  One that has a real-valued or integer-valued                    •  One that has a set-valued domain
domain.                                           composed of a set of symbols.
•  Such as age, height, grade, frequency, etc.                      •  Such as Gender = {M,F},
Education = {High School, BS, MS, PhD},
etc.
ContinuousDiscrete
•  Take on a finite or countably infinite set       •  Take on any real value
•  Such as integer, grade, number of object, etc. •  Such as height, weight, size, etc.
3147

---

## Page 047 — Attributes
*[Contains 16 embedded image(s)/diagram(s)]*

Attributes
Data Representation
Nominal
•  Attribute values in the domain are unordered.
•  Can only equality (=) compare.
•  Such as gender, type of hair, etc.
Categorical Attributes                       Ordinal
•  Attribute values are ordered.
•  Can both equality (=) and inequality (<, >) compare.
•  Such as education, feel (unhappy, OK, happy), etc.
48

---

## Page 048 — Attributes
*[Contains 1 embedded image(s)/diagram(s)]*

Attributes
Data Representation
Ratio-scaled
•  Can compute both differences and ratio between values,
•  For example, age.
•   If Jone is 20 years old and Jim is 10 years old.
• We can say that Jone older than Jim with 10 years.
• We can say that Jone is twice as old as Jim.
Interval-scaledNumeric Attributes
•  Can compute only differences (addition or subtraction)
•  For example, temperature measured in ˚C or ˚F.
•   If it is 20 ˚C on one day and 10 ˚C on previous
day
• We can talk about a temperature drop of 10˚C.
• We cannot say that it is twice as cold as the previous day.
49

---

## Page 049 — Attributes

Attributes
Data Representation
Summary of data types and scale measures
Provides               Nominal          Ordinal        Interval-scaled     Ratio-scaled
The order of values is known                                    /                   /                   /
“Count,” aka “Frequency of                  /                   /                   /                   /
Distribution”
Mode                                        /                   /                   /                   /
Median                                                          /                   /                   /
Mean                                                                                /                   /
Can quantify the difference                                                          /                   /
between each values
Can add or subtract values                                                           /                   /
Can multiple and divide values                                                                           /
Has “true zero”                                                                                           /
https://www.mymarketresearchmethods.com/types-of-data-nominal-ordinal-interval-ratio/
50

---

## Page 050 — Encoding of Categorical Data

Encoding of Categorical Data
Preparing Data
• Most of Machine learning algorithms can not handle categorical variables.
→We convert them to numerical values.
Nominal variable
One Hot Encoding
• Map each category to a vector that contains 1 and 0
•  1 - presence of the feature
Gender                        isMale    isFemale  isOther      •  0 - absence of the feature
Male                           1        0        0
Female                         0        1        0
Other                          0        0        1
51

---

## Page 051 — Encoding of Categorical Data
*[Contains 2 embedded image(s)/diagram(s)]*

Encoding of Categorical Data
Preparing Data
Ordinal
Ordinal Encoding
• The encoding of variables retains the ordinal nature of the variable
• Each category is assigned a value from 1 through the number of possible values by considering
the order of values.
Temperature                      Temperature
1                        Cold
2                  Warm
3                      Hot
4                        Very Hot
52

---

## Page 052 — Encoding of Categorical Data

Encoding of Categorical Data
Preparing Data
Practice
How can we encode the following categorical data?
Align                            Hair
Bad                              Black
Neutral                        Bronze
Good                       Brown
Gold
Gray
53

---

## Page 053 — Normalization and Standardization
*[Contains 2 embedded image(s)/diagram(s)]*

Normalization and Standardization
Preparing Data
Normalization
Scale a variable to have a values between 0 and 1
𝑥−𝑥𝑚𝑖𝑛
𝑥𝑛𝑜𝑟𝑚𝑎𝑙𝑖𝑧𝑒𝑑=Min-Max Normalization:                             𝑥𝑚𝑎𝑥− 𝑥𝑚𝑖𝑛
Data distribution before normalized         Data distribution after normalized
3854

---

## Page 054 — Normalization and Standardization
*[Contains 4 embedded image(s)/diagram(s)]*

Normalization and Standardization
Preparing Data
Standardization
Transforms data to have a mean of zero and a standard deviation of 1.
Z-score Standardization
𝑥−𝑥̅
𝑥𝑠𝑡𝑎𝑛𝑑𝑎𝑟𝑑𝑖𝑧𝑒𝑑=
𝑆. 𝐷.
Data distribution before standardized       Data distribution after standardized
55

---

## Page 055 — Data Quality
*[Contains 1 embedded image(s)/diagram(s)]*

Data Quality
Preparing Data
Data should be:
•  Accurate and Precise
•  Complete – Does not have "unknown" or "missing" values
•  Consistency – Two data items in the data set contradict each other
•  Valid – Conform to defined business rules or constraints
•  Uniform – Using the same units of measure in all systems
•  Unique – Does not contain duplicates
Source:
http://itsadeliverything.com/wordpress/images//accuracy-
vs-precision.jpg
56

---

## Page 056 — Data Cleaning
*[Contains 4 embedded image(s)/diagram(s)]*

Data Cleaning
Preparing Data
Data Cleaning is the process of detecting and correcting/removing corrupt or inaccurate
records from a record set
Detect                      Correct
Identifying incomplete,          Replacing, modifying, or
Data                                                                     Cleaned Data                          incorrect, inaccurate or          deleting the dirty or
irrelevant parts of the data      coarse data
57

---

## Page 057 — Inconsistent Datatypes

Inconsistent Datatypes
Preparing Data >> Data Cleaning
We expect that:
Values in a particular attribute must be of a particular datatype, e.g., Boolean, numeric (integer or
real), date, etc.
1 – Living Characters
Values in align and alive are inconsistent datatype                                                                        0 – Deceased Characters
name             id       align      eye          hair    gender    alive   appearances first_appear  publisher
𝑋1              𝑋2        𝑋3         𝑋4           𝑋5        𝑋6        𝑋7           𝑋8            𝑋9            𝑋10
Spider-Man (Peter  Secret    Good   Hazel Eyes  Brown Hair Male      1    4043       Aug-62      marvel
𝐱1
Parker)
Captain America    Public    Good   Blue Eyes   White Hair Male   Living     3360       Mar-41     marvel
𝐱2    (Steven Rogers)                                                        Characters
…        …     …     …       …     …     …      …       …      …
Natalia Romanova   Public       1   Green Eyes  Red Hair   Female Living     1050        Apr-64      marvel
𝐱𝑛
(Earth-616)                                                             Characters
1 – Good
0 – Bad
58

---

## Page 058 — Inconsistent Datatypes

Inconsistent Datatypes
Preparing Data >> Data Cleaning
How to address the Inconsistent datatypes
•  Choose an appropriate datatype
•  Transform values in another datatype into the selected datatype
1 – Living Characters
Values in align and alive are inconsistent datatype                                                                        0 – Deceased Characters
name             id       align      eye          hair    gender    alive   appearances first_appear  publisher
𝑋1              𝑋2        𝑋3         𝑋4           𝑋5        𝑋6        𝑋7           𝑋8            𝑋9            𝑋10
Spider-Man (Peter  Secret   Good   Hazel Eyes  Brown Hair Male   Living1    4043       Aug-62      marvel
𝐱1     Parker)                                                               Characters
Captain America    Public    Good   Blue Eyes   White Hair Male   Living     3360       Mar-41     marvel
𝐱2    (Steven Rogers)                                                        Characters
…        …     …      …       …     …     …      …       …      …
Natalia Romanova   Public       1   Green Eyes  Red Hair   Female Living     1050        Apr-64      marvel                        Good𝐱𝑛
(Earth-616)                                                             Characters
1 – Good
0 – Bad
59

---

## Page 059 — Missing Value

IQ     Job performance
𝑋1              𝑋2Missing Value
Preparing Data >> Data Cleaning                    𝐱1   78        NA
𝐱2   84        NA
We expect that:                                      𝐱3   84        NA
All required measures are known.                                                           𝐱4   85        NA
𝐱5   99           7
Job performances of 𝐱1,𝐱2,𝐱3
𝐱6   105          10
and 𝐱4are unknow.
𝐱7   105          11They are missing value.
𝐱8   106          15
𝐱9   108          10
𝐱10  112          10
𝐱11  113          12
𝐱12  115          14
𝐱13  118          16
𝐱14  134          12                                                    60

---

## Page 060 — Missing Value

Missing Value
Preparing Data >> Data Cleaning
How to deal with the missing value
Single Imputation: Generate a single replacement value for each missing data point.
•  Arithmetic Mean Imputation
•  replaces missing values with mean of available values
•  Regression Imputation
•  replaces missing values with predicted scores from a regression equation
•  Hot-deck Imputation
•  A collection of techniques that impute the missing values with scores from “similar”
datapoints, such as nearest neighbor hot-deck and last observation carried forward.
•  and etc.
61

---

## Page 061 — Missing Value
*[Contains 1 embedded image(s)/diagram(s)]*

IQ       Job performance
𝑋1                𝑋2Missing Value
Preparing Data >> Data Cleaning                         𝐱1     78          11.70NA
𝐱2     84          11.70NA
Example of Arithmetic Mean Imputation                                                                  𝐱3     84          11.70NA
1.  Compute the arithmetic mean of X2 from                                                                  𝐱4     85          11.70NA
available values
𝐱5     99            7
2.  Replace the missing values of X2 by the
𝐱6    105            10
arithmetic mean
𝐱7    105            11
𝐱8    106            15
𝐱9    108            10
Mean = 11.70
𝐱10    112            10
𝐱11    113            12
𝐱12    115            14
𝐱13    118            16
𝐱14    134            12
62

---

## Page 062 — Missing Value

IQ       Job performance
𝑋1                𝑋2Missing Value
Preparing Data >> Data Cleaning         𝐱1     78          7.529NA       𝐽𝑃= 0.123 78 + −2.065 = 7.529
𝐱2     84          8.267NA       𝐽𝑃= 0.123 84 + −2.065 = 8.267
Example of Regression
𝐱3     84          8.267NA       𝐽𝑃= 0.123 84 + −2.065 = 8.267Imputation
𝐱4     85          8.390NA       𝐽𝑃= 0.123 85 + −2.065 = 8.390
1.  Estimate a set of                                                   𝐱5     99            7
regression equations                                                   𝐱6    105            10
2.  Generate predicted values                                                   𝐱7    105            11
for the incomplete
𝐱8    106            15
variables
𝐱9    108            10
3.    Fill in the missing values                              𝐽𝑃= 𝛽1 𝐼𝐼𝐼+ 𝛽0
𝐱10    112            10
𝐱11    113            12
incomplete variables    complete varia
𝐱12    115            14
= 0.123(𝐼𝐼𝐼) + (−2.065)
𝐱13    118            16
𝐱14    134            12

---

## Page 063 — Duplicate Data

Duplicate Data
Preparing Data >> Data Cleaning
We expect that:
A data should appear on the dataset one time
name             id       align      eye          hair    gender    alive   appearances first_appear  publisher
𝑋1              𝑋2        𝑋3         𝑋4           𝑋5        𝑋6        𝑋7           𝑋8            𝑋9            𝑋10
Spider-Man (Peter  Secret    Good   Hazel Eyes  Brown Hair Male   Living     4043       Aug-62      marvel
𝐱1      Parker)                                                                Characters
Captain America    Public    Good   Blue Eyes   White Hair Male   Living     3360       Mar-41     marvel
𝐱2     (Steven Rogers)                                                        Characters
Spider-Man (Peter  Secret    Good   Hazel Eyes   Black Hair  Male   Living    NA         Aug-62      marvel
𝐱3      Parker)                                                               Characters
…        …     …     …       …     …     …      …       …      …
Natalia Romanova   Public    Good   Green Eyes  Red Hair   Female Living     1050        Apr-64      marvel
𝐱100      (Earth-616)                                                             Characters
We have two recodes of Spider-Man. So, the two recodes are duplicate data
Moreover, one contradicts each other
64

---

## Page 064 — Duplicate Data

Duplicate Data
Preparing Data >> Data Cleaning
How to deal with the duplicate data
1.  Select one recode that is up-to-date and accurate
2. Remove the others
name             id       align      eye          hair    gender    alive   appearances first_appear  publisher
𝑋1              𝑋2        𝑋3         𝑋4           𝑋5        𝑋6        𝑋7           𝑋8            𝑋9            𝑋10
Spider-Man (Peter  Secret    Good   Hazel Eyes  Brown Hair Male   Living     4043       Aug-62      marvel
𝐱1      Parker)                                                                Characters
Captain America    Public    Good   Blue Eyes   White Hair Male   Living     3360       Mar-41     marvel
𝐱2     (Steven Rogers)                                                        Characters
Spider-Man (Peter  Secret    Good   Hazel Eyes   Black Hair  Male   Living    NA         Aug-62      marvel 𝐱𝐱
3   Parker)                                                               Characters
…        …     …     …       …     …     …      …       …      …
Natalia Romanova   Public    Good   Green Eyes  Red Hair   Female Living     1050        Apr-64      marvel
𝐱100      (Earth-616)                                                             Characters
We have two recodes of Spider-Man. So, the two recodes are duplicate data
65

---

## Page 065 — Descriptive Analysis

Descriptive Analysis
66

---

## Page 066 — Mean, Median and Mode
*[Contains 2 embedded image(s)/diagram(s)]*

Mean, Median and Mode
Descriptive Statistics
𝑋1  𝑋2 …   𝑋10
𝐱1
…
𝐱𝑛                                                  A distribution in statistics is a
function that shows:
Values                                                   •  thevariablepossible(x-axis)values for a
of                                                   • how often they occur (y-
axis).
Frequency
We can slice a feature/variable and
describe it as a data distribution.
Values
67

---

## Page 067 — Mean, Median and Mode
*[Contains 1 embedded image(s)/diagram(s)]*

Mean, Median and Mode
Descriptive Statistics
Mean
•  A measure of a central or typical value for a probability distribution.
•  The sum of all measurements divided by the number of observations in the data set.
Example:
Job performance: 7, 10, 11, 15, 10, 10, 12, 14, 16, 12
Mean of job performance:
7+10+11+15+10+10+12+14+16+12   117
𝑥̅ =                 =  = 11.7
10                   10
68

---

## Page 068 — Mean, Median and Mode
*[Contains 2 embedded image(s)/diagram(s)]*

Mean, Median and Mode
Descriptive Statistics
Median
•  Reflect the central tendency of the sample in such a way that it is uninfluenced by extreme values or
outliners.
•  The middle value that separates the higher half from the lower half of the data set.
•  To compute the middle value, we need to arrange all the numbers from smallest to greatest.
•  Then,
Example:
Job performance: 7, 10, 11, 15, 10, 10, 12, 14, 16, 12
Median of job performance:                                                   11.5
7      10     10     10     11     12     12     14     15     16
𝑥5       𝑥6                                                                                                                                    69

---

## Page 069 — Mean, Median and Mode
*[Contains 3 embedded image(s)/diagram(s)]*

Mean, Median and Mode
Descriptive Statistics
Mode
•  The most frequent value in the data set.
Example:
Job performance: 7, 10, 11, 15, 10, 10, 12, 14, 16, 12
Mode of job performance:
7      10     11     12     14     15     16
Mode
70

---

## Page 070 — Mean, Median and Mode
*[Contains 1 embedded image(s)/diagram(s)]*

Mean, Median and Mode
Descriptive Statistics
Geometric visualization of the mode, median and mean of an arbitrary probability density function
Source: https://codeburst.io/2-important-statistics-terms-you-need-to-know-in-
data-science-skewness-and-kurtosis-388fef94eeaa
71

---

## Page 071 — Mean, Median and Mode

Mean, Median and Mode
Descriptive Statistics
Recall:
Provides                     Categorical Attribute               Numerical Attribute
Nominal          Ordinal        Interval-scaled     Ratio-scaled
Mode                         /                   /                   /                   /
Median                                            /                   /                   /
Mean                                                                  /                   /
72

---

## Page 072 — Variance and Standard Deviation
*[Contains 23 embedded image(s)/diagram(s)]*

Variance and Standard Deviation
Descriptive Statistics
Standard Deviation (SD, s)
•  A measure that is used to quantify the amount of variation or dispersion of a set of data values.
•  A low standard deviation indicates that the data points tend to be close to the mean.
•  A high standard deviation indicates that the data points are spread out over a wider range of values.
Source:
https://en.wikipedia.org/wiki/Standard_deviation#/
media/File:Comparison_standard_deviations.svg
73

---

## Page 073 — Variance and Standard Deviation
*[Contains 1 embedded image(s)/diagram(s)]*

Variance and Standard Deviation
Descriptive Statistics
Standard Deviation (SD, s)
The formula for the sample standard deviation is
0.4
0.3                                   Dark blue is one standard deviation on either side of the mean.
0.2                       34.1%  34.1%
0.1
2.1%                             2.1%            Source:
0.1%                                         0.1%                    13.6%               13.6%                                                                       https://en.wikipedia.org/wiki/Standard_deviation#/media/
0.0                                                                       File:Standard_deviation_diagram.svg
−3σ    −2σ    −1σ     0     1σ     2σ     3σ
SD                                                                                      74

---

## Page 074 — Variance and Standard Deviation
*[Contains 1 embedded image(s)/diagram(s)]*

Variance and Standard Deviation
Descriptive Statistics
Variance (𝝈)
• How far a set of numbers are spread out from their average value.
•   It is the square of the standard deviation
0.4
0.3
0.2                       34.1%  34.1%
0.1
2.1%                             2.1%
0.1%                                         0.1%                    13.6%               13.6%                                                                     Source:
0.0                                                                      https://en.wikipedia.org/wiki/Standard_deviation#/media/
−3σ    −2σ    −1σ     0     1σ     2σ     3σ                                                                      File:Standard_deviation_diagram.svg
Variance                                                                                      75

---

## Page 075 — Variance and Standard Deviation
*[Contains 2 embedded image(s)/diagram(s)]*

Variance and Standard Deviation
Descriptive Statistics                                                                                    𝟐                                                              Job performance 𝑥𝑖    𝑥𝑖−𝑥̅       𝑥𝑖−𝑥̅
7Example                                                                                          -4.7         22.09
10                                                                                                    -1.7          2.89
•  Job performance; X={7, 10, 11, 15, 10, 10, 12, 14, 16, 12}         11                                                                                                    -0.7          0.49
•  Mean of job performance 𝑥̅ : 11.7                                                                15                                                                                              3.3          10.89
10                                                                                                    -1.7          2.89
1
•  Standard Deviation; 𝑠=     ∑𝑛                                                                10                                                                                                    -1.7          2.89                                      𝑖=1 𝑖𝑥−𝑥̅ 2 = 2.71                            𝑛−1
12                                                                                              0.3           0.09
•  Variance; var(𝑋𝑋) = 𝑆𝐷2 = 2.712 = 7.34                      14                                                                                              2.3           5.29
16                                                                                              4.3          18.49
12                                                                                              0.3           0.09
66.1
2.71
76

---

## Page 076 — Skewness and Kurtosis
*[Contains 1 embedded image(s)/diagram(s)]*

Skewness and Kurtosis
Descriptive Statistics
Skewness
• Skewness is usually described as a measure of a dataset’s symmetry – or lack of symmetry.
• The normal distribution has a skewness of 0.
Source: https://codeburst.io/2-important-statistics-terms-you-need-to-know-in-data-science-
skewness-and-kurtosis-388fef94eeaa
77

---

## Page 077 — Skewness and Kurtosis
*[Contains 1 embedded image(s)/diagram(s)]*

Skewness and Kurtosis
Descriptive Statistics
Kurtosis
• Measures the tail-heaviness of the distribution.
• The excess kurtosis for a standard normal distribution is 0.
Source: https://www.statext.com/android/kurtosis.html
78

---

## Page 078 — Covariance Matrix
*[Contains 2 embedded image(s)/diagram(s)]*

Covariance Matrix
Descriptive Statistics
𝑋1  𝑋2 …   𝑋10
𝐱1
The joint variability of two random variables   …
can be described by covariance
𝐱𝑛
𝑋10
We can slice any variables/features                𝑋2
and display them as a scatter plot
79

---

## Page 079 — Covariance Matrix
*[Contains 1 embedded image(s)/diagram(s)]*

Covariance Matrix
Descriptive Statistics
Covariance
• How much two random variables vary together.
•  The covariance of random variables X and 𝑌, denoted by cov X, 𝑌  can be computed by:
•  The value of covariance lies between −∞and +∞.
80

---

## Page 080 — Covariance Matrix
*[Contains 7 embedded image(s)/diagram(s)]*

Covariance Matrix
Descriptive Statistics
Example
IQ     Job performance                                                    18
X          Y                                                                                      16
𝐱1     99           7                -12.5         -4.7           58.75                                                                                      14
𝐱2     105          10                -6.5          -1.7           11.05                                                                                      12                                                                                                                                                                                                                                                                                                                                                                                                                                                                        performance
𝐱3     105          11                -6.5          -0.7            4.55                                                                                                                            Job 10
𝐱4     106          15                -5.5          3.3           -18.15
8
𝐱5     108          10                -3.5          -1.7            5.95               100     110     120     130     140
𝐱6     112          10                0.5          -1.7            -0.85                                   IQ
𝐱7     113          12                1.5          0.3            0.45
𝐱8     115          14                3.5          2.3            8.05                                𝑛                                                                               1
cov X, 𝑌=          𝑥𝑖−𝑥̅ 𝑦𝑖− 𝑦
𝐱9     118          16                6.5          4.3           27.95             𝑛−1
𝑖=1
𝐱10    134          12              22.5          0.3            6.75                                                                                104.5
Mean   111.5          11.7                 SUM                     cov X, 𝑌=    = 11.61                                                                    104.5                                                                       9
What dose it men?
81

---

## Page 081 — Covariance Matrix
*[Contains 1 embedded image(s)/diagram(s)]*

Covariance Matrix
Descriptive Statistics
Covariance
Source:
https://acadgild.com/
blog/covariance-and-
correlation
A positive covariance     A negative covariance  A zero covariance
means both variables      means the variables    means there is no
tend to move upward or      will move away from     relationship.
downward in value at the   each other.                                                                                                                                   82
same time.

---

## Page 082 — Covariance Matrix

Covariance Matrix
Descriptive Statistics
Correlation
•  Unit measure of change between two variables change with respect to each other.
•  A normalized form of covariance.
cov X, 𝑌
corr X, 𝑌=
𝑠𝑋𝑠Y
•  The value of correlation lies between −1 and +1.
•   If the correlation coefficient is one, it means that if one variable moves a given amount, the second
moves proportionally in the same direction.
•   If correlation coefficient is zero, no relationship exists between the variables.
•   If correlation coefficient is –1, it means that one variable increases, the other variable decreases
proportionally.
83

---

## Page 083 — Covariance Matrix
*[Contains 1 embedded image(s)/diagram(s)]*

Covariance Matrix
Descriptive Statistics
Perfect          High         Low                    Low          High           Perfect
Positive          Positive         Positive        No          Negative       Negative       Negative
Correlation      Correlation     Correlation    Correlation     Correlation    Correlation     Correlation
1          0.9        0.5       0          -0.5       -0.9         -1
The value of covariance lies between −1 and +1.
•   If the correlation coefficient is one, it means that if one variable moves a given amount, the second
moves proportionally in the same direction.
•   If correlation coefficient is zero, no relationship exists between the variables.
•   If correlation coefficient is –1, it means that one variable increases, the other variable decreases
proportionally.
84

---

## Page 084 — Covariance Matrix
*[Contains 5 embedded image(s)/diagram(s)]*

Covariance Matrix
Descriptive Statistics
Example
IQ     Job performance
X          Y
𝐱1     99           7
𝐱2     105          10           cov X, 𝑌= 11.61
𝐱3     105          11                                                           11.61      11.61                                            cov X, 𝑌
=       =     = 0.44                                    corr X, 𝑌=    𝐱4     106          15                                𝑠𝑠𝑋F     9.70 × 2.71   26.287
𝐱5     108          10
18
𝐱6     112          10
16
𝐱7     113          12
14
𝐱8     115          14
12    𝐱9     118          16                                                                                                                              performance
Job 10   𝐱10    134          12
Mean   111.5          11.7                         8
100     110     120     130     140
SD     9.70           2.71
IQ
85

---

## Page 085 — Covariance Matrix

Covariance Matrix
Descriptive Statistics
Covariance Matrix
•  A matrix whose element in the i, j position is the covariance between the i-th and j-th
features.
X1               X2                    X10
X1  X2 …   X10
X1   cov X1, X1    cov X1, X2  ⋯  cov X1, X10
𝐱1                                                     X2   cov X2, X1    cov X2, X2  ⋯  cov X2, X10
𝐶=
…                                                                ⋮                   ⋮      ⋱            ⋮
X10  cov X10, X1   cov X10, X2  ⋯  cov X10, X10        𝐱𝑛
Data Matrix                                      Covariance Matrix
86

---

## Page 086 — Correlation Heatmap
*[Contains 2 embedded image(s)/diagram(s)]*

There are different correlation
coefficients. We used Pearson‘s
coefficient, which measures linear
correlations.Correlation Heatmap
Correlation
between reasons
for accidents                                                                                                               Colors show
strength of
correlation
Correlation
between premiums
and losses
87

---

## Page 087 — ANOVA (Analysis of Variance)

ANOVA (Analysis of Variance)
• ANOVA is used to test whether there are significant differences between the means of
multiple groups by comparing the variance between groups with the variance within groups.
• Hypotheses:
• H₀ (Null Hypothesis): The means of all groups are equal.
• H₁ (Alternative Hypothesis): At least one pair of group means are different.
• F-statistic: Calculated by dividing the variance between groups by the variance within
groups. The higher the F value, the more likely the means of the groups differ.
• p-value: Used to assess the likelihood that the observed result occurred by chance. If the p-
value is less than 0.05, it indicates a statistically significant difference between groups.
• Usage: ANOVA is commonly used when comparing the means of more than two groups,
such as comparing test scores of students from three different schools.
88

---

## Page 088 — [Untitled Slide]
*[Contains 1 embedded image(s)/diagram(s)]*

89

---

## Page 089 — # Generating sample data import pandas as pd ColumnNames=['FuelType','CarPrice']
*[Contains 1 embedded image(s)/diagram(s)]*

# Generating sample data
import pandas as pd
ColumnNames=['FuelType','CarPrice']
DataValues= [[  'Petrol',   2000],
[  'Petrol',   2100],
[  'Petrol',   1900],
[  'Petrol',   2150],
[  'Petrol',   2100],
[  'Petrol',   2200],
[  'Petrol',   1950],
[  'Diesel',   2500],
[  'Diesel',   2700],
[  'Diesel',   2900],
[  'Diesel',   2850],
[  'Diesel',   2600],
[  'Diesel',   2500],
[  'Diesel',   2700],
[  'CNG',   1500],
[  'CNG',   1400],
[  'CNG',   1600],
[  'CNG',   1650],
[  'CNG',   1600],
[  'CNG',   1500],
[  'CNG',   1500]]
#Create the Data Frame
CarData=pd.DataFrame(data=DataValues,columns=ColumnNames)
print(CarData)
# Generating boxplot for CarPrice Vs FuelType
CarData.boxplot(column='CarPrice', by='FuelType', figsize=(5,6))
90

---

## Page 090 — P-Value for Anova is: 4.3558466424602e-12 F_onewayResult(statistic=155.65229110512132, pvalue=4.3558466424602e-12)
*[Contains 1 embedded image(s)/diagram(s)]*

# f_oneway() function takes the group data as input and
# returns F-statistic and P-value
from scipy.stats import f_oneway
# Running the one-way anova test between CarPrice and
FuelTypes
# Assumption(H0) is that FuelType and CarPrices are NOT
correlated
# Finds out the Prices data for each FuelType as a list
CategoryGroupLists=CarData.groupby('FuelType')['CarPric
e'].apply(list)
# Performing the ANOVA test
AnovaResults = f_oneway(*CategoryGroupLists)
print('P-Value for Anova is: ', AnovaResults[1])
print(AnovaResults)
P-Value for Anova is: 4.3558466424602e-12
F_onewayResult(statistic=155.65229110512132, pvalue=4.3558466424602e-12)
91

---

## Page 091 — # Generating sample data import pandas as pd ColumnNames=['FuelType','CarPrice']
*[Contains 1 embedded image(s)/diagram(s)]*

# Generating sample data
import pandas as pd
ColumnNames=['FuelType','CarPrice']
DataValues= [[  'Petrol',   2000],
[  'Petrol',   2300],
[  'Petrol',   1900],
[  'Petrol',   2150],
[  'Petrol',   2200],
[  'Petrol',   2250],
[  'Petrol',   1950],
[  'Diesel',   1900],
[  'Diesel',   2200],
[  'Diesel',   1950],
[  'Diesel',   1950],
[  'Diesel',   1900],
[  'Diesel',   2100],
[  'Diesel',   2000],
[  'CNG',   2100],
[  'CNG',   2000],
[  'CNG',   1900],
[  'CNG',   2450],
[  'CNG',   2150],
[  'CNG',   1800],
[  'CNG',   2200]]
#Create the Data Frame
CarData=pd.DataFrame(data=DataValues,columns=ColumnNames)
print(CarData)
# Generating boxplot for CarPrice Vs FuelType
CarData.boxplot(column='CarPrice', by='FuelType', figsize=(5,6))
92

---

## Page 092 — P-Value for Anova is: 0.45748021716275267 F_onewayResult(statistic=0.8170028818443805, pvalue=0.45748021716275267)
*[Contains 1 embedded image(s)/diagram(s)]*

# f_oneway() function takes the group data as input and
# returns F-statistic and P-value
from scipy.stats import f_oneway
# Running the one-way anova test between CarPrice and
FuelTypes
# Assumption(H0) is that FuelType and CarPrices are NOT
correlated
# Finds out the Prices data for each FuelType as a list
CategoryGroupLists=CarData.groupby('FuelType')['CarPric
e'].apply(list)
# Performing the ANOVA test
AnovaResults = f_oneway(*CategoryGroupLists)
print('P-Value for Anova is: ', AnovaResults[1])
print(AnovaResults)
P-Value for Anova is: 0.45748021716275267
F_onewayResult(statistic=0.8170028818443805, pvalue=0.45748021716275267)
93

---

## Page 093 — Chi-square Test

Chi-square Test
• The Chi-square test is used to assess the relationship between categorical variables by
comparing observed frequencies with expected frequencies.
• Hypotheses:
• H₀ (Null Hypothesis): There is no relationship between the categorical variables.
• H₁ (Alternative Hypothesis): There is a relationship between the categorical variables.
• Chi-square statistic (χ²): Calculated by summing the squared differences between
observed and expected frequencies. A higher chi-square value indicates a stronger
relationship between variables.
• p-value: Used to assess the likelihood that the observed result occurred by chance. If the p-
value is less than 0.05, it indicates a statistically significant relationship between the
variables.
• Usage: Chi-square is commonly used to test the association between two categorical
variables, such as testing whether smoking is related to heart disease.
94

---

## Page 094 — [Untitled Slide]
*[Contains 1 embedded image(s)/diagram(s)]*

95

---

## Page 095 — [Untitled Slide]
*[Contains 1 embedded image(s)/diagram(s)]*

96

---

## Page 096 — DataValues = [ [480, 28, 'M', 610000, 'No'], [480, 42, 'M', 140000, 'No'], [480, 29, 'F', 420000, 'No'],
*[Contains 1 embedded image(s)/diagram(s)]*

ColumnNames = ['CIBIL', 'AGE', 'GENDER', 'SALARY', 'APPROVE_LOAN']
DataValues = [
[480, 28, 'M', 610000, 'No'],
[480, 42, 'M', 140000, 'No'],
[480, 29, 'F', 420000, 'No'],
[490, 30, 'M', 420000, 'No'],
[500, 27, 'M', 420000, 'No'],
[510, 34, 'F', 190000, 'No'],
[550, 24, 'M', 330000, 'No'],
[560, 34, 'M', 160000, 'No'],
[560, 25, 'F', 300000, 'Yes'],
[570, 34, 'M', 450000, 'No'],
[590, 30, 'F', 140000, 'Yes'],
[600, 33, 'M', 600000, 'No'],
[600, 22, 'M', 400000, 'No'],
[600, 25, 'F', 490000, 'Yes'],
[610, 32, 'M', 120000, 'Yes'],
[630, 29, 'F', 360000, 'Yes'],
[630, 30, 'M', 480000, 'Yes'],
[660, 29, 'F', 460000, 'Yes'],
[700, 32, 'M', 470000, 'No'],
[740, 28, 'F', 400000, 'Yes']
]
#Create the Data Frame
LoanData=pd.DataFrame(data=DataValues,columns=ColumnNames)
print(LoanData)
#########################################################
# Cross tabulation between GENDER and APPROVE_LOAN
CrosstabResult=pd.crosstab(index=LoanData['GENDER'],columns=LoanData['APPROVE_LOA
N'])
print(CrosstabResult)
# Grouped bar chart between GENDER and APPROVE_LOAN
97CrosstabResult.plot.bar(figsize=(7,4), rot=0)

---

## Page 097 — P-Value of the ChiSq Test is: 0.03212125119157755 Chi2ContingencyResult(statistic=4.592013888888888, pvalue=0.03212125119157755,
*[Contains 1 embedded image(s)/diagram(s)]*

# Cross tabulation between GENDER and APPROVE_LOAN
CrosstabResult=pd.crosstab(index=LoanData['GENDER'],columns=LoanData['APPROVE_LOAN'])
print(CrosstabResult)
# importing the required function
from scipy.stats import chi2_contingency
# Performing Chi-sq test
ChiSqResult = chi2_contingency(CrosstabResult)
# P-Value is the Probability of H0 being True
print('The P-Value of the ChiSq Test is:', ChiSqResult[1])
print(ChiSqResult)
P-Value of the ChiSq Test is: 0.03212125119157755
Chi2ContingencyResult(statistic=4.592013888888888, pvalue=0.03212125119157755,
dof=1, expected_freq=array([[4.8, 3.2], [7.2, 4.8]]))
98

---

## Page 098 — # Creating a sample data frame import pandas as pd ColumnNames=['CIBIL','AGE','GENDER' ,'SALARY', 'APPROVE_LOAN']
*[Contains 1 embedded image(s)/diagram(s)]*

# Creating a sample data frame
import pandas as pd
ColumnNames=['CIBIL','AGE','GENDER' ,'SALARY', 'APPROVE_LOAN']
DataValues=[ [480, 28, 'M', 610000, 'Yes'],
[480, 42, 'M',140000, 'No'],
[480, 29, 'F',420000, 'No'],
[490, 30, 'M',420000, 'No'],
[500, 27, 'M',420000, 'No'],
[510, 34, 'F',190000, 'No'],
[550, 24, 'M',330000, 'Yes'],
[560, 34, 'M',160000, 'Yes'],
[560, 25, 'F',300000, 'Yes'],
[570, 34, 'M',450000, 'Yes'],
[590, 30, 'F',140000, 'Yes'],
[600, 33, 'M',600000, 'Yes'],
[600, 22, 'M',400000, 'Yes'],
[600, 25, 'F',490000, 'Yes'],
[610, 32, 'M',120000, 'Yes'],
[630, 29, 'F',360000, 'Yes'],
[630, 30, 'M',480000, 'Yes'],
[660, 29, 'F',460000, 'Yes'],
[700, 32, 'M',470000, 'Yes'],
[740, 28, 'M',400000, 'Yes']]
#Create the Data Frame
LoanData=pd.DataFrame(data=DataValues,columns=ColumnNames)
print(LoanData)
#########################################################
# Cross tabulation between GENDER and APPROVE_LOAN
CrosstabResult=pd.crosstab(index=LoanData['GENDER'],columns=LoanData['APPRO
VE_LOAN'])
print(CrosstabResult)
99
# Grouped bar chart between GENDER and APPROVE_LOAN
CrosstabResult.plot.bar(figsize=(7,4), rot=0)

---

## Page 099 — The P-Value of the ChiSq Test is: 1.0 Chi2ContingencyResult(statistic=0.0, pvalue=1.0, dof=1,
*[Contains 1 embedded image(s)/diagram(s)]*

# Cross tabulation between GENDER and APPROVE_LOAN
CrosstabResult=pd.crosstab(index=LoanData['GENDER'],columns=LoanData['APPROVE_LOAN'])
print(CrosstabResult)
# importing the required function
from scipy.stats import chi2_contingency
# Performing Chi-sq test
ChiSqResult = chi2_contingency(CrosstabResult)
# P-Value is the Probability of H0 being True
print('The P-Value of the ChiSq Test is:', ChiSqResult[1])
print(ChiSqResult)
The P-Value of the ChiSq Test is: 1.0
Chi2ContingencyResult(statistic=0.0, pvalue=1.0, dof=1,
expected_freq=array([[1.75, 5.25], [3.25, 9.75]]))
100

---

## Page 100 — Basic Data Visualization

Basic Data Visualization
101

---

## Page 101 — Visualization for Numerical Data
*[Contains 1 embedded image(s)/diagram(s)]*

Visualization for Numerical Data
Data Visualization
Histogram
•  A histogram takes as input a numeric variable only.
•  The variable is cut into several bins
•  The number of observation per bin is represented by the height of the bar.
160
Bin of Age    Count                   140
Age   … … …                                                                                       120
0-5        36
𝐱𝐱1 35                                                                     100
80                                        6-10       19                                                    Count        𝐱𝐱2 25
60                                        11-15      18
…  …                                                                      40
…       …                                                                                       20
𝐱𝐱𝑛62
61-65      16                         0
𝐴𝑔𝑒∈{0,75}                                        66-70      3
Data                  71-75      3                                                     Age (Year)
Histogram
102

---

## Page 102 — Visualization for Numerical Data
*[Contains 2 embedded image(s)/diagram(s)]*

Visualization for Numerical Data
Data Visualization
Density
•  Visualize the underlying probability distribution of the data by drawing an
appropriate continuous curve.
•  This curve needs to be estimated from the data using kernel density estimation.
160
140
120
100
80      Count
60
40
20
0
Age (Year)
Density plot                                                                                                                                   103
Histogram

---

## Page 103 — Visualization for Numerical Data
*[Contains 3 embedded image(s)/diagram(s)]*

Visualization for Numerical Data
Data Visualization
Boxplot
Boxplot gives a nice summary of one or several distributions.
Line that divides the box
into 2 parts represents the
median of the data Extreme lines show the highest and
lowest value excluding outliers
The end of the box shows the third
and first quartiles.
Image Source: Claus O. Wilke (2019), Fundamentals of     Anatomy of a boxplot                                                                                                                                     104Data Visualization. USA: O’Reilly Media, Inc.

---

## Page 104 — Visualization for Numerical Data
*[Contains 1 embedded image(s)/diagram(s)]*

Visualization for Numerical Data
Data Visualization
Boxplot
Mean daily temperatures in Lincoln, NE,
visualized as boxplots.
Source: Claus O. Wilke (2019), Fundamentals of Data
Visualization. USA: O’Reilly Media, Inc.
105

---

## Page 105 — Visualization for Numerical Data
*[Contains 1 embedded image(s)/diagram(s)]*

Visualization for Numerical Data
Data Visualization
Ridgeline Plot
•  The distribution of a numerical value for several groups.
•  Distribution can be represented using histograms or density plots, all aligned to the
same horizontal scale and presented with a slight overlap.
Temperatures in Lincoln, NE, in 2016,
visualized as a ridgeline plot. For each
month, we show the distribution of daily
mean temperatures measured in
Fahrenheit.
Source: Claus O. Wilke (2019), Fundamentals of Data
Visualization. USA: O’Reilly Media, Inc.
106

---

## Page 106 — Visualization for Numerical Data
*[Contains 1 embedded image(s)/diagram(s)]*

Visualization for Numerical Data
Data Visualization
Scatterplot
•  Displays the relationship between 2 numeric variables.
•  For each data point, the value of its first variable is represented on the X axis, the
second on the Y axis.
Head length versus body mass for 123 blue jays. The
birds’ sex is indicated by color. At the same body mass,
male birds tend to have longer heads (and specifically,
longer bills) than female birds.
Source: Claus O. Wilke (2019), Fundamentals of Data Visualization.
USA: O’Reilly Media, Inc.                                           107

---

## Page 107 — Visualization for Numerical Data
*[Contains 1 embedded image(s)/diagram(s)]*

Visualization for Numerical Data
Data Visualization
Heatmap
•  Representation of data where the individual values contained in a matrix are
represented as colors.
•   It is really useful to display a general view of numerical data, not to extract specific
data point.
Internet adoption over time, for select countries.
Countries were ordered by the year in which
their internet usage first exceeded 20%.
Source: Claus O. Wilke (2019), Fundamentals of Data
Visualization. USA: O’Reilly Media, Inc.
108

---

## Page 108 — Visualization for Categorical Data
*[Contains 1 embedded image(s)/diagram(s)]*

Visualization for Categorical Data
Data Visualization
Bar Plot
•  Each entity of the categoric variable is represented as a bar.
•  The size of the bar represents its numeric value.
categoric variable
109

---

## Page 109 — Visualization for Categorical Data
*[Contains 1 embedded image(s)/diagram(s)]*

Visualization for Categorical Data
Data Visualization
Different Types of Bar Plots
Clustered Bar Plot
Sub group
Cluster/group
110

---

## Page 110 — Visualization for Categorical Data
*[Contains 1 embedded image(s)/diagram(s)]*

Visualization for Categorical Data
Data Visualization
Different Types of Bar Plots
Stack Bar Plot
Numeric value of
a sub group                      Summation of numeric values
of all sub groups
Sub groups
Group
111

---

## Page 111 — Visualization for Categorical Data
*[Contains 1 embedded image(s)/diagram(s)]*

Visualization for Categorical Data
Data Visualization
Different Types of Bar Plots
100% Stack Bar Plot
Proportional to
the fraction of the total.   Sub groups
Group
112

---

## Page 112 — Descriptive Statistics
*[Contains 1 embedded image(s)/diagram(s)]*

Descriptive Statistics
i                            ii
X      y         x      y
10.00   8.04     10.00   9.14
8.00   6.95      8.00   8.14                 Anscombe‘s Quartet
13.00   7.58     13.00   8.74
9.00   8.81      9.00   8.77
11.00   8.33     11.00   9.26
14.00   9.96     14.00   8.10
6.00   7.24      6.00   6.13
4.00   4.26      4.00   3.10
Have the same                    12.00  10.84     12.00   9.13
7.00   4.82      7.00   7.26• Mean
5.00   5.68      5.00   4.74
• standard deviation                              iii                  iv
x      y         x      y• correlation between
10.00   7.46      8.00   6.58
x and y                               8.00   6.77      8.00   5.76
13.00  12.74      8.00   7.71• linear regression
9.00   7.11      8.00   8.84
11.00   7.81      8.00   8.47
14.00   8.84      8.00   7.04
6.00   6.08      8.00   5.25
4.00   5.39     19.00  12.50
12.00   8.15      8.00   5.56
7.00   6.42      8.00   7.91
5.00   5.73      8.00   6.89
113

---

## Page 113 — DescriptiveDeceptive Statistics
*[Contains 5 embedded image(s)/diagram(s)]*

DescriptiveDeceptive Statistics
i                            ii
X      y         x      y
10.00   8.04     10.00   9.14
8.00   6.95      8.00   8.14                 Anscombe‘s Quartet
13.00   7.58     13.00   8.74
9.00   8.81      9.00   8.77
11.00   8.33     11.00   9.26
14.00   9.96     14.00   8.10
6.00   7.24      6.00   6.13
4.00   4.26      4.00   3.10
Have the same                    12.00  10.84     12.00   9.13
7.00   4.82      7.00   7.26• Mean
5.00   5.68      5.00   4.74
• standard deviation                              iii                  iv
x      y         x      y• correlation between
10.00   7.46      8.00   6.58
x and y                               8.00   6.77      8.00   5.76
13.00  12.74      8.00   7.71• linear regression
9.00   7.11      8.00   8.84
11.00   7.81      8.00   8.47
14.00   8.84      8.00   7.04
6.00   6.08      8.00   5.25
4.00   5.39     19.00  12.50
12.00   8.15      8.00   5.56
7.00   6.42      8.00   7.91
5.00   5.73      8.00   6.89
114

---
