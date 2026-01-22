# Password Strength Checker

A comprehensive password strength analysis tool for Kali Linux.

**Author:** ATHULSAYAND

## Features
- ✅ Length analysis
- ✅ Character variety checking
- ✅ Pattern detection (sequential, repeated, keyboard patterns)
- ✅ Entropy calculation
- ✅ Common password detection
- ✅ Visual strength indicators with color coding
- ✅ Detailed security recommendations

## Installation
```bash
git clone https://github.com/ATHULSAYAND/password-strength-checker.git
cd password-strength-checker
chmod +x passwd_checker.py
```

## Usage

**Interactive Mode:**
```bash
python3 passwd_checker.py
```

**Command Line Mode:**
```bash
python3 passwd_checker.py "YourPassword123"
```

**System-wide Installation:**
```bash
sudo cp passwd_checker.py /usr/local/bin/passwd-checker
sudo chmod +x /usr/local/bin/passwd-checker
passwd-checker
```

## Examples
```bash
# Check a weak password
python3 passwd_checker.py "password123"

# Check a strong password
python3 passwd_checker.py "MyS3cur3P@ssw0rd!2024"
```

## Requirements
- Python 3.x
- Linux OS (tested on Kali Linux)

## License
MIT License

## Contact
- GitHub: [@ATHULSAYAND](https://github.com/ATHULSAYAND)
- Email: athulsayand523@gmail.com
