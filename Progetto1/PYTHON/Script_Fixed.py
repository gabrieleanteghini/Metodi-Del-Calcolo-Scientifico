import numpy as np
import scipy as sc
import time
from sys import platform
import platform
import csv
from scipy.io import mmread
from memory_profiler import profile

#specifica del path
path = "C:\\Users\\Gabriele\\Desktop\\Progetto_Metodi_Calcoli\\MatrixVerify\\"
result_file = open('result1.csv', 'a')
result_file.write('Software,System,Matrix,Relative Error,Execution Time (sec),Memory (MB)\n')

#check della matrice se è definita positivamente o meno
def CheckMatrixPositive(ATest):
    eigvals = np.linalg.eigvals(ATest)
    if np.all(eigvals > 0):
        print("Matrix is positive definite")
    else:
        print("Matrix is not positive definite")

#check della matrice se è simmetrica
def isSimmetric(ATest):
    return np.array_equal(ATest, ATest.T)

#applico cholensky
def CalculateCholensky(ATest):
    # Calculate the Cholesky decomposition
    L = np.linalg.cholesky(ATest)

    # Calculate the solution of the linear system
    b = np.dot(ATest, np.ones(ATest.shape[0]))
    Y = np.linalg.solve(L, b)

    X = np.linalg.solve(L.T, Y)
    return X

#calcolo dell'errore relativo
def relativeError(x, xe):
    return np.linalg.norm(x - xe) / np.linalg.norm(xe)

#eseguo l'algoritmo
@profile
def executeAlgo():
    
    # Check Operative System
    system = platform.system()
            
    for MatrixList in ["ex15"]:
        A = mmread(path + MatrixList).toarray()
        # Start timer
        start = time.process_time()

        X = CalculateCholensky(A)

        # Stop timer
        end = time.process_time()

        Xe = np.ones(A.shape[0])

        print("The result of decomposition of Cholesky is: ")
        print(X)

        # Check relative error solution
        Rel_error = relativeError(X, Xe)
        print("Relative error is: ", Rel_error)

        # Check time execution
        Execution_time = str(end - start)
        print(f"Time execution of Cholesky: {Execution_time} ms")
            
        # Check Used Memory
        Used_mem = end - start

        # Write the results to the output file
        result_file.write(f'Python,{system},{MatrixList},{Rel_error},{Execution_time},{Used_mem}\n')

executeAlgo()