// The exam-pool questions from the final-exam study guide (Ulaby 7e, Chapters 7–9).
// page = the page in the PDF where the question starts; g = its number inside the guide.
const EXAM_NAME = 'EM Final';
const GUIDE = 'guides/EM_Final_Chapters_7-9_Study_Guide.pdf';
const CHAPTERS = [
  { ch: 7, name: 'Plane-wave propagation', file: GUIDE },
  { ch: 8, name: 'Reflection and transmission', file: GUIDE },
  { ch: 9, name: 'Radiation and antennas', file: GUIDE }
];

const QUESTIONS = [
  { id: '7.01', ch: 7, g: 'Q1.1', src: 'HW6 Q1', title: 'Lossless wave from H: direction, up, λ, εr and E', page: 15 },
  { id: '7.02', ch: 7, g: 'Q1.2', src: 'Recitation 5, Problem 7.3', title: 'Phasor E with μr = 2.4: λ, f, εr and H', page: 17 },
  { id: '7.03', ch: 7, g: 'Q2.1', src: 'HW6 Q2', title: '60 MHz wave in dry soil: E and H from a measured point', page: 19 },
  { id: '7.04', ch: 7, g: 'Q2.2', src: 'Recitation 5, Problem 7.6', title: 'Two-component H: λ, εr and E', page: 21 },
  { id: '7.05', ch: 7, g: 'Q2.3', src: 'Recitation 5, Problem 7.11', title: 'Circular H phasor: |E| at x = 0 over time', page: 22 },
  { id: '7.06', ch: 7, g: 'Q3.1', src: 'HW6 Q3', title: 'Polarization of ±z waves with sine and cosine parts', page: 24 },
  { id: '7.07', ch: 7, g: 'Q3.2', src: 'HW7 Q3(a)', title: '50 MHz RHC wave: write the incident phasor', page: 25 },
  { id: '7.08', ch: 7, g: 'Q4.1', src: 'HW6 Q4', title: 'From ηc = 28.1∠45° and δs: σ, λ and up', page: 26 },
  { id: '7.09', ch: 7, g: 'Q4.2', src: 'Recitation 5, Problem 7.27', title: 'Lossy medium: E from a decaying H', page: 27 },
  { id: '7.10', ch: 7, g: 'Q5.1', src: 'HW6 Q5', title: 'Copper coax at 10 MHz: δs, Rs and R′', page: 29 },
  { id: '7.11', ch: 7, g: 'Q6.1', src: 'HW6 Q6', title: 'Elliptical wave: power through a 20 m² aperture', page: 30 },
  { id: '7.12', ch: 7, g: 'Q6.2', src: 'HW6 Q7', title: 'Wave in water: Sav, attenuation and 40 dB depth', page: 31 },
  { id: '7.13', ch: 7, g: 'Q6.3', src: 'Recitation 5, Problem 7.36', title: 'From |E| and Sav: η, εr and up', page: 32 },
  { id: '8.01', ch: 8, g: 'Q1.1', src: 'HW7 Q1', title: 'Air into εr = 25: Γ, τ, SWR and power', page: 46 },
  { id: '8.02', ch: 8, g: 'Q1.2', src: 'Recitation 5, Problem 8.6', title: 'Air into εr = 36: Γ, power and nearest minimum', page: 48 },
  { id: '8.03', ch: 8, g: 'Q2.1', src: 'HW7 Q3', title: 'RHC wave onto εr = 9: reflected and transmitted fields', page: 50 },
  { id: '8.04', ch: 8, g: 'Q3.1', src: 'HW7 Q2', title: 'Two dielectric layers: angles and sideways shift', page: 52 },
  { id: '8.05', ch: 8, g: 'Q3.2', src: 'Recitation 5, Problem 8.21', title: 'Ray through two layers: height on the screen', page: 53 },
  { id: '8.06', ch: 8, g: 'Q4.1', src: 'HW7 Q4', title: '⊥ wave into glass at 30°: Γ⊥, τ⊥, E and H', page: 54 },
  { id: '8.07', ch: 8, g: 'Q5.1', src: 'Recitation 5, Problem 8.38', title: 'TE field in a filled guide: mode, εr, cutoff, Hy', page: 56 },
  { id: '9.01', ch: 9, g: 'Q1.1', src: 'HW7 Q5', title: 'F = sin²θ cos²φ: maximum, D, Ωp, beamwidth', page: 69 },
  { id: '9.02', ch: 9, g: 'Q1.2', src: 'Recitation 5, Problem 9.4', title: 'Cone pattern up to 60°: D, Ωp, beamwidth', page: 71 },
  { id: '9.03', ch: 9, g: 'Q1.3', src: 'Recitation 5, Problem 9.11', title: 'F = e^(−20θ²): beamwidth, Ωp and D', page: 72 },
  { id: '9.04', ch: 9, g: 'Q1.4', src: 'HW7 Q6', title: 'Dish with a 2° beam: directivity in dB', page: 73 },
  { id: '9.05', ch: 9, g: 'Q2.1', src: 'HW7 Q7', title: '50 cm dipole at 1 MHz and 300 MHz: radiated power', page: 74 },
  { id: '9.06', ch: 9, g: 'Q3.1', src: 'HW7 Q8', title: 'Friis link: power density, received power, SNR', page: 76 }
];

// Question types, read from where each question comes from.
const TYPES = [
  { id: 'ex', name: 'Examples', short: 'Ex' },
  { id: 'hw', name: 'Homework', short: 'HW' },
  { id: 'rec', name: 'Recitation', short: 'Rec' }
];
// Only the types this guide has show up in the type menu.
const USED_TYPES = () => TYPES.filter((t) => QUESTIONS.some((q) => q.type === t.id));
QUESTIONS.forEach((q) => {
  q.type = /^Example/.test(q.src) ? 'ex' : /^HW/.test(q.src) ? 'hw' : 'rec';
  // A short source for the list: "Ex 4-1", "HW5 Q1", "Rec 4 · P4.18".
  q.short = q.src
    .replace(/^Example /, 'Ex ')
    .replace(/^Recitations? ([\d &]+), Problem (.+)$/, 'Rec $1 · P$2')
    .replace(/^Recitation (\d+)$/, 'Rec $1')
    .replace(/ \(Problem [^)]+\)$/, '');
});
