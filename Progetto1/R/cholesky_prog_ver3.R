#install.packages("R.matlab")
#library(R.matlab)

install.packages("Matrix")
library(Matrix)
install.packages("pryr")
library(pryr)

library(spam)
library(spam64)

setwd("/Users/riccardo/Desktop/Progetto1_MCS/R")

folder_path = '/Users/riccardo/Desktop/Progetto1_MCS/data/matrix_market'
file_dir <- list.files(path = folder_path, pattern = '*.mtx', full.names = TRUE)

for (i in seq_along(file_dir)) {
  gc()
  file_name <- file_dir[i]
  data <- read.MM(file_name)
  
  A = data
  xe <- rep(1, nrow(A))
  b <- as.spam(A%*%xe)
  
  #b <- apply(A, 1, sum)
  
  execution_time = system.time({
    # decomposizione di cholesky
    R <- tryCatch(
      {
        chol.spam(A)
      },
      error = function(e){
        print(e) # nel caso in cui la matrice non è definita positiva
      }
    )
    x <- solve.spam(R, b)
  })
  
  err_rel <- sqrt(sum((x - xe) ^ 2)) / sqrt(sum(xe^2))
  
  mem_mb_tot = sum(sapply(list(A, b, R, x, xe, data), object_size)) /1000000 # conversione da byte a MB
  
  write.table(data.frame("R", Sys.info()["sysname"], basename(file_name), "chol", err_rel, round(execution_time[3], 2), round(mem_mb_tot, 2)), 
              file = "result3.csv", sep = ",", append = TRUE, col.names = !file.exists("result1.csv"), row.names = FALSE)
  
  print(err_rel)
  print(execution_time)
  print(mem_mb_tot)
  
  
  rm(A, b, R, x, xe, data)
}




