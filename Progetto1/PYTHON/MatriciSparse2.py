from datetime import datetime

import numpy as np
import scipy.linalg as sc

import time
import csv
import platform

from scipy.sparse.linalg import spsolve
from scipy.sparse import csr_matrix
from scipy.io import mmread
from cvxopt import matrix

# Install memory_profiler
#!pip install memory_profiler

# pip show memory_profiler
import psutil
from memory_profiler import memory_usage

PATH = "/Users/riccardo/Desktop/Progetto1_MCS/data/matrix_market/"
OUTPATH_HEADER = ['Software', 'System', 'Matrix', 'Dimension', 'Relative Error', 'Execution Time (sec)', 'Memory (MB)']


def CheckMatrixPositive(ATest):
    eigvals = np.linalg.eigvals(ATest)
    if np.all(eigvals > 0):
        print("Matrix is positive definite")
    else:
        print("Matrix is not positive definite")

def isSimmetric(ATest):
    return np.array_equal(ATest, ATest.T)

def calculateFunction(matrixList):

    # Read Matrix and convert to Compressed Sparse Row matrix
    M = mmread(PATH + matrixList).tocsc()

    # Print Matrix Name and Dimension
    print("Matrix: ", matrixList)
    dim = M.shape
    print("Dimension: ", M.shape)
    
    # Identify the matrix
    Xe = np.ones(M.shape[0])

    # b Vector
    b = M * Xe

    # Start timer
    #startT = time.process_time()
    startT = datetime.now()
    print(startT)
    # Start Memory
    startM = psutil.swap_memory()[1] / (1024 ** 2)

    # Decomposition Cholesky
    #M = sc.cholesky(M.todense(), lower=True)

    # Calculate the solution of the linear system
    X = spsolve(M, b, use_umfpack=True)

    #End Memory
    endM = max(memory_usage((spsolve, (M, b)))) + (psutil.swap_memory()[1] / (1024 ** 2))

    # Stop timer
    # endT = time.process_time()
    endT = datetime.now()
    print(endT)
    # Calculate relative error
    rel_Error = np.linalg.norm(X - Xe) / np.linalg.norm(Xe)

    # Calculate execution time - memory usage
    exec_Time = (endT - startT)
    exec_Mem = (endM - startM)

    # Check relative error solution
    print("Relative error is: ", np.linalg.norm(X - Xe) / np.linalg.norm(Xe))

    # Check time execution
    print("Time execution of Cholesky: " + str((endT - startT)), " s")

    # Check memory usage
    print("Memory used: " + str(endM - startM), " MB")

    # Check Operative System
    system = platform.system()
    
    return system, dim, rel_Error, exec_Time, exec_Mem
             
def writeCSV():
    with open('resultMatrixSparse.csv', 'w', newline='\n') as ris:

        result = csv.writer(ris)
        result.writerow(OUTPATH_HEADER) 

        for matrixList in ["apache2.mtx"]: #["ex15.mtx", "shallow_water1.mtx", "cfd1.mtx"] : #, "cfd2.mtx", "parabolic_fem.mtx", "apache2.mtx"] :
            
            system, dim, rel_Error, exec_Time, exec_Mem = calculateFunction(matrixList)

            # Write on csv file
            result.writerow(['Python', system, matrixList, dim, rel_Error, exec_Time, exec_Mem])            


if __name__ == "__main__":
    writeCSV()
