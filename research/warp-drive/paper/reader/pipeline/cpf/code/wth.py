import sys, os, time, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cpf
t = time.process_time()
r = cpf.weights_theta()
print(json.dumps(dict(theta_over_U=r, cpu=time.process_time() - t)))
