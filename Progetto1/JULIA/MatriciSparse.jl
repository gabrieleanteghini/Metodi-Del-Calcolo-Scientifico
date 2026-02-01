using Pkg

# For install some package
#Pkg.add("CSV")
#Pkg.add("MatrixMarket")
#Pkg.add("SparseArrays")
#Pkg.add("Tables")
#Pkg.add("LinearAlgebra")
#Pkg.add("DataFrames")
#Pkg.add("SuiteSparse")
#Pkg.add("IterativeSolvers")

using IterativeSolvers
using LinearAlgebra, DataFrames
using SparseArrays, MatrixMarket, CSV, Tables

const PATH = "C:\\Users\\Messa\\Desktop\\ProgettoMetododelCalcoloScientifico\\MatrixVerify\\"
const OUTPATH_HEADER = DataFrame(Name = "Software", Kernel = "System", Matrix = "Matrix", Dimension = "Dimension", Error = "Relative Error", Time = "Execution Time (sec)", Memory = "Memory (MB)")

function choleskyRis(matrixList)

    # Read Matrix and convert to Compressed Sparse Row matrix
    pathRis = string(PATH, matrixList)
    M = mmread(pathRis)
    MUpdate = sparse(M)
    
    dim = size(MUpdate)
    
    # Check if matrix is positive definite
    if(isposdef(MUpdate))
        if(issymmetric(MUpdate))

            Xe = ones(size(MUpdate, 1))
            b = MUpdate * Xe

            # Cholesky factorization
            X = cholesky(MUpdate) \ b
        
            # Compute relative error
            relativeError = (norm(X - Xe) / norm(Xe))
            
            
            sumM = Base.summarysize(MUpdate) / 1024 ^ 2 + Base.summarysize(M) / 1024 ^ 2 + Base.summarysize(b) / 1024 ^ 2 + 
                   Base.summarysize(Xe) / 1024 ^ 2 + Base.summarysize(X) / 1024 ^ 2
            
            sumT = @elapsed(cholesky(MUpdate))
            
            return dim, relativeError, sumM, sumT, matrixList
        end
    end
end

function writeCSV()

    CSV.write("resultMatrixJL.csv", OUTPATH_HEADER, append = true, header = true)

    for matrixList in ["ex15.mtx", "shallow_water1.mtx", "cfd1.mtx", "cfd2.mtx", "parabolic_fem.mtx", "apache2.mtx", "StocF-1465.mtx", "Flan_1565.mtx"]
        dim, relativeError, sumM, sumT, matrixList = choleskyRis(matrixList)

        """
        println("Software: ", "JuliaLang")
        println("System: ", Sys.KERNEL)
        println("Matrix: ", matrixList)
        println("Dimension: ", dim)
        println("Relative Error: ", relativeError)
        println("Memory used: ", sumM, " MB")
        println("Time execution of Cholesky: ", sumT, " s")
        """

        df = DataFrame(Name = "JuliaLang", Kernel = Sys.KERNEL, Matrix = matrixList, Dimension = dim, Error = relativeError, Time = sumT, Memory = sumM)
        CSV.write("resultMatrixJL.csv", df, append = true)
    end
end

writeCSV()