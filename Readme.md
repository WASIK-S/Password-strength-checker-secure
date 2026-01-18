# Password Strength Checker 🔐

A security-focused web application that evaluates password strength
using entropy calculation, pattern detection, and real-world attack
simulation. The project is designed following cybersecurity best
practices and mapped to the CIA Triad.

---

## 🚀 Features

- Entropy-based password strength calculation
- Detection of common and human-pattern passwords
- Estimated crack-time simulation
- Server-side validation (no client-side bypass)
- Rate limiting to prevent abuse
- Secure Flask architecture
- CIA Triad aligned security design

---

## 🛡️ Security Design (CIA Triad)

### Confidentiality
- Passwords are never stored or logged
- Passwords exist only in memory during request processing
- Debug mode disabled in production
- Secrets handled via environment variables

### Integrity
- Server-side validation only
- Pattern and entropy checks cannot be bypassed
- Secure routing and request handling

### Availability
- Input length limits
- Rate limiting enabled
- Graceful error handling

---

## 🧪 Real-World Testing

The application was tested against:
- Weak password reuse
- Human pattern-based passwords
- Symbol inflation attacks
- Availability abuse (DoS-style inputs)
- Client-side bypass attempts

All tests are documented in `docs/real_world_testing.md`.

---

## 🛠️ Tech Stack

- Python
- Flask
- Jinja2
- Flask-Limiter
- Linux (Kali)

---

## ▶️ How to Run Locally

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
export SECRET_KEY="your-secret-key"
python run.py
