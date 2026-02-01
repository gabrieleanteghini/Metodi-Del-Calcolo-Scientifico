% ripulisco tutte le variabili
clear;

result_file = fopen('result3.csv', 'a');
fprintf(result_file,'Software,System,Matrix,Decomposition,Relative Error,Execution Time (sec),Memory (MB)\n');

folder_path = '/Users/riccardo/Desktop/Progetto1_MCS/data/mat/';
file_dir = dir(fullfile(folder_path, '*.mat'));

for i = 1:length(file_dir)
    file_name = file_dir(i).name;
    full_path = strcat(folder_path, file_name);
    disp(full_path);
    
    mat = load(full_path);
    %definisco la matrice A
    A = mat.Problem.A;
    
    % inizio conteggio tempo
    tic;
   
    dA = decomposition(A, 'chol');
    xe = ones(length(A), 1);
    b = A*xe;
    x = dA\b;
    
    %fine conteggio tempo
    execution_time = toc;    
    
    % calcolo l'errore relativo
    err_rel = norm(x - xe) / norm(xe);
    
    disp(['Tempo impiegato: ', num2str(execution_time)]);
    disp(['Errore relativo: ', num2str(err_rel)]);
    
    % per visualizzare le variabili e la loro dimensione in memoria
    whos;
    
    size_sum = sum(vertcat(whos('A', 'R', 'b', 'x', 'xe', 'mat').bytes));
    
    % conversione da bytes a mb
    spazio = size_sum / 1024^2;

    if(ispc)
        system = 'Windows';
    else
        system = 'Linux';
    end
    
    fprintf(result_file,'%s,%s,%s,%s,%g,%0.2f,%0.2f\n','MATLAB',system,file_name, dA.Type(), err_rel, execution_time, spazio);
    clear('A', 'R', 'b', 'x', 'xe', 'mat');

end

fclose(result_file);
