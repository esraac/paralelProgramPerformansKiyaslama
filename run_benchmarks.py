import subprocess
import time
import os

def run_command(command):
    try:
        result = subprocess.run(command, shell=True, capture_output=True, text=True)
        if result.returncode != 0:
            return None, result.stderr
        return result.stdout.strip(), None
    except Exception as e:
        return None, str(e)

def parse_time(output):

    try:
        lines = output.split('\n')
        for line in lines:
            if "Sure" in line:
                return float(line.split(':')[1].split('saniye')[0].strip())
    except:
        return None
    return None

def main():
    N = 420  
    processors = [1, 2, 3, 4, 5, 6]
    
    print(f"--- Deney Baslatiliyor (N={N}) ---")
    
    run_command(f"python3 generate_matrices.py {N}")

    
    results = {"C": {}, "Python": {}}
    
    for p in processors:
        print(f"P={p} icin calistiriliyor...")
        
        if os.path.exists("matrix_mul"):
            stdout, stderr = run_command(f"mpiexec -n {p} ./matrix_mul")
            #stdout, stderr = run_command(f"mpiexec --oversubscribe -n {p} python3 matrix_mul.py")
            t_p = parse_time(stdout)
            if t_p:
                results["C"][p] = t_p
        
        stdout, stderr = run_command(f"mpiexec -n {p} python3 matrix_mul.py")
        #stdout, stderr = run_command(f"mpiexec --oversubscribe -n {p} python3 matrix_mul.py")
        t_p = parse_time(stdout)
        if t_p:
            results["Python"][p] = t_p

    print("\n" + "="*60)
    print(f"{'Dil':<10} {'P':<5} {'T_P (s)':<12} {'Speedup (S)':<12} {'Efficiency (E)':<12}")
    print("-" * 60)
    
    for lang in ["C", "Python"]:
        if not results[lang]: continue
        t1 = results[lang].get(1)
        for p in processors:
            tp = results[lang].get(p)
            if tp:
                s = t1 / tp if t1 else 0
                e = s / p
                print(f"{lang:<10} {p:<5} {tp:<12.4f} {s:<12.2f} {e:<12.2f}")
    
    print("="*60)
    print("\nNot: Eger tabloda veri eksikse MPI kurulumunuzu kontrol edin.")

if __name__ == "__main__":
    main()
