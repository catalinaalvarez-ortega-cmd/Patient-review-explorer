# Week 1 — Experimental Notes

## 1. TF-IDF Baseline Evaluation

This week, we worked on a statistical method called TF-IDF
(Term Frequency-Inverse Document Frequency). It measures
the importance of a word in a document within a collection
or corpus, taking into account its frequency in the document
and its frequency across the corpus.

In this project, we considered whether a common word such
as "medication" could be less discriminative than a more
specific term such as "insomnia".

We focused on three variables in the corpus:

- **benefitsReview:** descriptions of therapeutic benefits.
- **sideEffectsReview:** descriptions of reported side effects.
- **commentsReview:** descriptions of patients' experiences
  and opinions.

These three variables were combined into a single text
for each patient review.

### 1.1 Good Results

**Query:**

`python baseline_search.py "difficulty sleeping"`

**Results:**

| Rank | Medication | Similarity score | Description |
|---|---|---:|---|
| 1 | Lunesta | 0.398 | Falling asleep and sleep duration |
| 2 | Buspar | 0.355 | Explicit mention of difficulty sleeping |
| 3 | Lexapro | 0.266 | Difficulty sleeping as a side effect |
| 4 | Chantix | 0.259 | Sleeping difficulty |
| 5 | Diazepam | 0.244 | Mention of a sleeping disorder |

**Observations:**

- The query retrieves relevant reviews through exact and
  partial lexical matches.
- For instance, "sleeping disorder" is a partial lexical
  match for "difficulty sleeping".
- However, the system does not distinguish between
  medications used to treat sleep disorders and medications
  that cause them as side effects.

### 1.2 Synonym Comparison

**Query:**

`python baseline_search.py "insomnia"`

**Results:**

| Rank | Medication | Similarity score |
|---|---|---:|
| 1 | Ambien | 0.357 |
| 2 | Ambien | 0.354 |
| 3 | Trazodone | 0.345 |
| 4 | Halcion | 0.274 |
| 5 | Nexium | 0.260 |

**Observations:**

Although "insomnia" and "difficulty sleeping" are
semantically related, they retrieve entirely different
sets of documents.

This illustrates the lexical sensitivity of TF-IDF.
The system relies on word matching rather than semantic
similarity.

### 1.3 Bad Results

**Query:**

`python baseline_search.py "medications that helped me sleep without causing adverse reactions"`

**Results:**

| Rank | Medication | Similarity score | Description |
|---|---|---:|---|
| 1 | Erythra-derm | 0.246 | Acne treatment |
| 2 | Flonase | 0.245 | Allergic reactions |
| 3 | Proscar | 0.235 | Hair loss |
| 4 | Nexium | 0.199 | Severe side effects |
| 5 | Mirapex | 0.175 | Partially relevant: pain and sleep-related experiences |

**Observations:**

- Lexical matching does not necessarily reflect semantic
  relevance.
- Most of the retrieved reviews do not correspond to the
  intended meaning of the query.
- The system does not understand the negation expressed
  by "without".
- The system struggles to distinguish between therapeutic
  benefits and adverse effects.

### 1.4 TF-IDF Limitations

- TF-IDF has difficulty recognising synonyms and
  semantically related expressions.
- The system does not distinguish between symptoms being
  treated and symptoms reported as side effects.
- TF-IDF does not adequately capture negation. For example,
  "no headaches" could receive a high similarity score
  for a query about headaches.
- The system relies on lexical similarity rather than
  contextual understanding.

These observations are based on the displayed review
excerpts rather than a complete manual evaluation of
the retrieved documents.

These queries will be reused in Week 6 to compare the
TF-IDF baseline with semantic search.

## 2. Time Capsule

### 2.1 Experimental Setup

| Parameter | Description |
|---|---|
| Model | Qwen 2.5 7B |
| Model identifier | `qwen2.5:7b` |
| Platform | Ollama |
| Execution | Local |
| Python script | `llm_check.py` |
| Access to the corpus | No |
| RAG | No |

The objective of this experiment was to evaluate the
ability of a local language model to answer a specific
question about our corpus without having access to its
documents.

### 2.2 Question

> In the Druglib.com dataset, what benefits and side
> effects did the patient who reported quitting smoking
> without physical withdrawal experience when taking
> Chantix?

### 2.3 Original LLM Response

To provide a detailed answer, I would need to access the
specific data from the Druglib.com dataset or have the
exact information you're referring to. However, since I
can't directly access external databases, I can provide
a general overview of the types of benefits and side
effects that patients might report while taking Chantix
(varenicline) to quit smoking, based on common experiences
and medical literature.

#### Benefits of Taking Chantix to Quit Smoking

1. **Increased Likelihood of Quitting**: Studies have shown
   that patients using Chantix are more likely to quit
   smoking compared to those using placebo or other forms
   of support, such as nicotine patches or gum.
2. **Reduced Cravings**: Many patients report a significant
   reduction in cravings for cigarettes.
3. **Milder Withdrawal Symptoms**: While Chantix does not
   eliminate withdrawal symptoms entirely, it can make
   them more manageable and less intense.
4. **Improved Mood**: Some patients experience improved
   mood and reduced anxiety.

#### Side Effects of Taking Chantix

1. **Nervous System Effects**: Common side effects include
   headache, dizziness, and insomnia.
2. **Gastrointestinal Issues**: Nausea, vomiting, and
   diarrhea are frequently reported.
3. **Psychiatric Effects**: Although rare, patients might
   experience depression, suicidal thoughts, or psychiatric
   symptoms. It's important to note that the FDA requires
   a warning label about the potential for these side
   effects.
4. **CNS Effects**: Drowsiness and fatigue are also common.
5. **Other Side Effects**: Some patients report muscle
   pain, changes in taste, and weight changes.

#### Specific to the Patient in Question

If the patient in question reported quitting smoking
without experiencing physical withdrawal symptoms, this
might indicate a unique response to the medication or
a particular lifestyle change that helped mitigate
withdrawal symptoms. However, this would be an uncommon
experience, as Chantix is known to help reduce withdrawal
symptoms and cravings.

For a more detailed and accurate response, you would need
to consult the specific data from the Druglib.com dataset
or review the patient's detailed medical records. If you
have specific details about the patient's experience,
you could share them, and I could provide a more tailored
response based on that information.

### 2.4 Observations

The model correctly recognised that it did not have
access to the Druglib.com dataset. Instead of answering
the specific question, it provided general information
about the therapeutic benefits and side effects of
Chantix.

Although some of this information may be relevant to
the medication, the model was unable to identify the
specific patient's experience.

The model also suggested possible explanations for the
absence of withdrawal symptoms, such as an individual
response to the medication or a lifestyle change.
However, these assumptions were not supported by
information from the corpus.

### 2.4 Observations and Limitations

The model correctly recognised that it did not have
access to the Druglib.com dataset. Instead of answering
the specific question, it provided general information
about the therapeutic benefits and side effects of
Chantix.

Although some of this information may be relevant to
the medication, the model was unable to identify the
specific patient's experience.

The model also suggested possible explanations for the
absence of withdrawal symptoms, such as an individual
response to the medication or a lifestyle change.
However, these assumptions were not supported by
information from the corpus.

| Criterion | Observation |
|---|---|
| Understanding of the question | The model understood the general topic |
| Access to the corpus | No access |
| Specificity | General information rather than a patient-specific answer |
| Contextual grounding | No supporting evidence from the corpus |
| Hallucination risk | Unverified assumptions about the patient's experience |
| Overall relevance | Partially relevant but insufficient to answer the question |

### 2.6 Limitations

- The model cannot retrieve information from documents
  that have not been provided.
- It relies on its pre-existing knowledge rather than
  evidence from the corpus.
- It may generate assumptions that are not supported
  by the original documents.
- It cannot provide a reliable patient-specific answer
  without the relevant context.

