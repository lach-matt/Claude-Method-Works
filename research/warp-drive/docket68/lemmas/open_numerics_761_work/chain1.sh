Y() { python3 -c "print((72**.5/$1)**(-1/8))"; }
nice -n 10 python3 cut.py 750 P 1.55 16 16 3.5 > q1.txt 2>&1
nice -n 10 python3 cut.py 750 P 1.7517 16 16 3.0 > q2.txt 2>&1
nice -n 10 python3 cut.py 750 P 1.7517 16 16 3.0 > q3.txt 2>&1
nice -n 10 python3 cut.py 801.7 P 1.7664 16 16 4.5 > q4.txt 2>&1
nice -n 10 python3 cut.py 801.7 P 1.7664 16 16 4.5 > q5.txt 2>&1
nice -n 10 python3 cut.py 801.7 P 1.7664 16 16 4.5 > q6.txt 2>&1
