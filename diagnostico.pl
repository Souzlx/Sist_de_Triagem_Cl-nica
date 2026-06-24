:- set_prolog_flag(encoding, utf8).
:- dynamic sintoma/1.

% ------------------------------------------------------------------------------
% Base de Diagnósticos (Regras de Inferência)
% ------------------------------------------------------------------------------

diagnostico(gripe) :- 
    sintoma(febre), sintoma(dores_no_corpo), sintoma(tosse), sintoma(dor_de_garganta), sintoma(fadiga).

diagnostico(resfriado_comum) :- 
    sintoma(coriza), sintoma(espirros), sintoma(tosse), sintoma(dor_de_garganta).

diagnostico(covid_19) :- 
    sintoma(febre), sintoma(tosse), sintoma(falta_de_ar), sintoma(perda_paladar_olfato), sintoma(fadiga).

diagnostico(pneumonia) :- 
    sintoma(febre), sintoma(tosse), sintoma(dor_no_peito), sintoma(falta_de_ar), sintoma(producao_de_muco).

diagnostico(bronquite) :- 
    sintoma(tosse), sintoma(producao_de_muco), sintoma(fadiga), sintoma(falta_de_ar).

diagnostico(gastrite) :- 
    sintoma(dor_no_estomago), sintoma(nausea), sintoma(perda_de_peso_inexplicavel), sintoma(falta_de_apetite).

diagnostico(gastroenterite) :- 
    sintoma(diarreia), sintoma(vomito), sintoma(febre), sintoma(dor_abdominal).

diagnostico(hipertensao_arterial) :- 
    sintoma(dor_de_cabeca), sintoma(tontura), sintoma(visao_embacada).

diagnostico(diabetes_tipo_2) :- 
    sintoma(fadiga), sintoma(aumento_da_sede), sintoma(aumento_da_miccao), sintoma(perda_de_peso_inexplicavel).

diagnostico(apendicite) :- 
    sintoma(dor_abdominal), sintoma(febre), sintoma(nausea), sintoma(perda_de_apetite).

diagnostico(sinusite) :- 
    sintoma(pressao_no_rosto), sintoma(coriza), sintoma(dor_de_cabeca), sintoma(tosse).

diagnostico(amigdalite) :- 
    sintoma(dor_de_garganta), sintoma(febre), sintoma(dificuldade_engolir), sintoma(inchaco_amigdalas).

diagnostico(asma) :- 
    sintoma(falta_de_ar), sintoma(chiado_ao_respirar), sintoma(dor_no_peito), sintoma(tosse).

diagnostico(enxaqueca) :- 
    sintoma(dor_de_cabeca), sintoma(nausea), sintoma(sensibilidade_luz_som).

diagnostico(infeccao_urinaria) :- 
    sintoma(dor_ao_urinar), sintoma(necessidade_frequente_urinar), sintoma(dor_abdominal).

% ------------------------------------------------------------------------------
% Motor de Controle de Base de Conhecimento
% ------------------------------------------------------------------------------

% Reseta a base de sintomas temporários a cada nova consulta
limpar_sintomas :- retractall(sintoma(_)).

% Recursividade para assertar lista de sintomas dinamicamente
adicionar_sintomas([]).
adicionar_sintomas([H|T]) :-
    assert(sintoma(H)),
    adicionar_sintomas(T).

% Predicado principal de diagnóstico:
% 1. Limpa sintomas antigos.
% 2. Adiciona os sintomas atuais do paciente na base.
% 3. Realiza a busca exaustiva (findall) por todos os diagnósticos que coincidem.
diagnosticar(Sintomas, Diagnostico) :-
    limpar_sintomas,
    adicionar_sintomas(Sintomas),
    findall(D, diagnostico(D), Lista),
    (Lista = [] -> Diagnostico = 'Nenhum diagnóstico identificado' ; Diagnostico = Lista).