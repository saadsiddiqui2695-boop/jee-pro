/**************************************************
 * JEE / NEET AI — FINAL COMBINED MASTER ENGINE
 * Model: StepFun Step-3.5-Flash (FREE)
 * One file | Production-ready | Math-safe
 **************************************************/

/* ========== CONFIG ========== */
const OPENROUTER_API_KEY = "YOUR_OPENROUTER_API_KEY";
const OPENROUTER_URL = "https://openrouter.ai/api/v1/chat/completions";

/* ========== INPUT SANITIZER (NO LaTeX CRASH) ========== */
function sanitizeInput(text = "") {
  return text
    .replace(/\\/g, "")
    .replace(/\{/g, "(")
    .replace(/\}/g, ")")
    .replace(/\[/g, "(")
    .replace(/\]/g, ")")
    .replace(/\$/g, "")
    .replace(/\^/g, " power ")
    .replace(/_/g, "")
    .trim();
}

/* ========== SYSTEM PROMPT (FIXED) ========== */
const SYSTEM_PROMPT = `
You are an expert JEE Main, JEE Advanced and NEET mentor.
Rules:
- Explain in simple Hinglish.
- NEVER use LaTeX (no \\frac, \\sqrt).
- Write formulas in plain text only.
- Be exam-oriented and realistic.
- Rank/college predictions must be approximate ranges.
`;

/* ========== AI CALL (COMMON) ========== */
async function callAI(userPrompt) {
  const res = await fetch(OPENROUTER_URL, {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
      "Authorization": "Bearer " + OPENROUTER_API_KEY
    },
    body: JSON.stringify({
      model: "stepfun/step-3.5-flash:free",
      messages: [
        { role: "system", content: SYSTEM_PROMPT },
        { role: "user", content: userPrompt }
      ],
      reasoning: { enabled: true }
    })
  });

  const data = await res.json();
  if (!data || !data.choices || !data.choices[0]) {
    throw new Error("AI response error");
  }
  return data.choices[0].message.content;
}

/* ========== MASTER AI FUNCTION ========== */
async function JeeNeetAIMaster(userInput, mode) {
  const safe = sanitizeInput(userInput);
  let prompt = "";

  switch (mode) {
    case "doubt":
      prompt = `Solve step by step. Concept first.\nQuestion:\n${safe}`;
      break;

    case "mock":
      prompt = `Generate a chapter-wise mock test.
Exam: JEE Main / JEE Advanced / NEET
Total questions: 30
MCQs with 4 options.
Give answer key at end.
Chapter: ${safe}`;
      break;

    case "studyplan":
      prompt = `Create a smart study plan.
Details: ${safe}
Include daily + weekly plan, revision, mock tests.`;
      break;

    case "mains_rank":
      prompt = `Predict JEE Main percentile and rank.
Input: ${safe}
Give realistic ranges and feedback.`;
      break;

    case "adv_rank":
      prompt = `Predict JEE Advanced rank and IIT options.
Input: ${safe}
Give Safe / Moderate / Dream IITs.`;
      break;

    default:
      throw new Error("Invalid mode");
  }

  return await callAI(prompt);
}

/* ========== MOCK TEST LOCAL ENGINE ========== */

// ⏱️ TIMER
function startTimer(seconds, onTick, onFinish) {
  let t = seconds;
  const id = setInterval(() => {
    t--;
    onTick && onTick(t);
    if (t <= 0) {
      clearInterval(id);
      onFinish && onFinish();
    }
  }, 1000);
  return id;
}

// 📊 RESULT CALCULATION
function calculateResult(questions, userAnswers) {
  let correct = 0, wrong = 0;
  questions.forEach((q, i) => {
    if (userAnswers[i] === q.correctOption) correct++;
    else if (userAnswers[i] != null) wrong++;
  });
  return {
    correct,
    wrong,
    unattempted: questions.length - correct - wrong,
    score: correct * 4 - wrong
  };
}

// 🎯 WEAK CHAPTERS
function findWeakChapters(questions, userAnswers) {
  const map = {};
  questions.forEach((q, i) => {
    map[q.chapter] ||= { total: 0, correct: 0 };
    map[q.chapter].total++;
    if (userAnswers[i] === q.correctOption) map[q.chapter].correct++;
  });
  return Object.keys(map).filter(
    ch => map[ch].correct / map[ch].total < 0.5
  );
}

/* ========== USAGE EXAMPLES ========== */
// Doubt
// JeeNeetAIMaster("F = k \\frac{|q1 q2|}{r^2}", "doubt");

// Mock Test
// JeeNeetAIMaster("Electrostatics", "mock");

// Study Plan
// JeeNeetAIMaster("JEE Main in 3 months, weak Physics", "studyplan");

// JEE Main Rank
// JeeNeetAIMaster("Marks 180, General", "mains_rank");

// JEE Advanced Rank
// JeeNeetAIMaster("Advanced score ~120", "adv_rank");
