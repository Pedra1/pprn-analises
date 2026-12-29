"""
Base oficial de dados, prazos, links governamentais verificados e peculiaridades estaduais (RN, CE, PB e PE)
para a etapa de Investigação Social — Item 17 do Edital nº 002/2026 (SEAD/SEAP-RN • Instituto Avalia)
e Edital de Convocação para a Investigação Social publicado em 17/12/2026.
"""

import datetime

# Datas oficiais retificadas pelo 1º Termo de Retificação (17/11/2026) — Cargo: Policial Penal
DATA_CONVOCACAO_IS = datetime.date(2027, 1, 8)
DATA_INICIO_ENVIO_IS = datetime.date(2027, 1, 8)
DATA_FIM_ENVIO_IS = datetime.date(2027, 1, 28)
DATA_RESULTADO_PRELIMINAR_IS = datetime.date(2027, 3, 2)
DATA_RECURSO_INICIO_IS = datetime.date(2027, 3, 3)
DATA_RECURSO_FIM_IS = datetime.date(2027, 3, 4)
DATA_RESULTADO_DEFINITIVO_IS = datetime.date(2027, 3, 10)

# Links oficiais da Banca Instituto Avalia (verificados via API oficial concurso 619)
LINKS_OFICIAIS_AVALIA = {
    "pagina_concurso": "https://www.avalia.org.br/concursos/619",
    "formulario_is": "https://www.avalia.org.br/concursos/619",
    "edital_abertura_pdf": "https://arquivos-site.avalia.org.br/publicacoes/56fb5694-f53f-42cf-ba88-b4e4f3481cce.pdf",
    "retificacao_cronograma_pdf": "https://arquivos-site.avalia.org.br/publicacoes/ab3ee954-9f8a-4b1e-aaf5-0c88e5302e21.pdf",
    "edital_convocacao_is_referencia_pdf": "https://arquivos-site.avalia.org.br/publicacoes/c6f2d737-fff0-429c-89a5-97d3cb40b31a.pdf",
    "assinador_govbr": "https://assinador.iti.br/",
}

# Caminho do documento institucional público (Ofício Circular PCIRN/ITEP-RN citando Portaria nº 013/2018-GDG-ITEP)
OFICIO_PCIRN_ITEP_PATH = "assets/docs_is/Oficio_Circular_23_2026_PCIRN_ITEP_Portaria_013_2018.pdf"
LINK_SISCERT_PCRN = "https://sinf2.policiacivil.rn.gov.br/siscert/Home/index"

CRONOGRAMA_IS = [
    {
        "evento": "Convocação oficial para a Investigação Social (Policial Penal)",
        "periodo": "08/01/2027",
        "referencia": "Anexo III Retificado (17/11/2026)",
        "destaque": "Publicada na mesma data do resultado definitivo do TAF.",
    },
    {
        "evento": "Preenchimento do Formulário Online + Upload de Foto e Certidões (PDF)",
        "periodo": "08/01/2027 a 28/01/2027 (até 23h59 BRT)",
        "referencia": "Subitens 17.3, 17.3.1 e 17.4",
        "destaque": "Prazo preclusivo de 21 dias corridos no portal do Instituto Avalia.",
    },
    {
        "evento": "Divulgação do Resultado Preliminar da Investigação Social",
        "periodo": "02/03/2027",
        "referencia": "Subitens 17.11 e 17.12",
        "destaque": "Lista nominal de APTOS; candidatos ausentes na lista consultam motivo em boletim individual.",
    },
    {
        "evento": "Prazo para Interposição de Recurso Administrativo",
        "periodo": "03/03/2027 a 04/03/2027",
        "referencia": "Subitens 17.14 e 20.1.10",
        "destaque": "2 dias úteis exclusivamente via sistema eletrônico do Instituto Avalia.",
    },
    {
        "evento": "Resultado Definitivo da Investigação Social + Convocação Curso de Formação",
        "periodo": "10/03/2027",
        "referencia": "Anexo III Retificado e Item 18.2",
        "destaque": "Nota: a Investigação Social possui caráter continuado até a posse (Item 17.13).",
    },
]

# Documentos Gerais, Federais, Nacionais e Declarações (comuns a candidatos de qualquer UF)
DOCUMENTOS_GERAIS_E_FEDERAIS = [
    {
        "id": "is_foto_fichamento",
        "alinea": "17.3.1 (Caput)",
        "titulo": "Fotografia Frontal do Rosto + Formulário Online preenchido",
        "orgao": "Candidato / Portal Instituto Avalia",
        "esfera": "Pessoal / Banca",
        "canal": "ONLINE",
        "custo": "Gratuito",
        "validade_regra": "Foto recente • Máx. 1 MB",
        "obrigatorio_para": "todos",
        "url_primaria": "https://www.avalia.org.br/concursos/619",
        "label_url_primaria": "Página Oficial do Concurso (Avalia — libera envio em 08/01)",
        "url_secundaria": None,
        "label_url_secundaria": None,
        "resumo": "Preenchimento integral do Formulário de Informações para Investigação Social e upload de foto frontal nítida em fundo branco (máximo de 1 MB).",
        "como_obter": (
            "Tire uma foto frontal recente contra parede ou fundo totalmente branco, bem iluminado, sem sombras fortes, "
            "sem boné, chapéu, óculos escuros ou acessórios que cubram o rosto. Verifique o tamanho do arquivo antes do envio: "
            "o limite estrito do subitem 17.3.1 é de 1 Megabyte (1.024 KB)."
        ),
        "alerta": "Selfies com fundo colorido/doméstico ou arquivos acima de 1 MB podem ser recusados pelo validador do sistema.",
    },
    {
        "id": "is_rg_cpf",
        "alinea": "Alínea a",
        "titulo": "Cópia do Documento de Identidade (RG ou CIN) e CPF",
        "orgao": "Órgão de Identificação Estadual / Receita Federal",
        "esfera": "Pessoal / Federal",
        "canal": "ONLINE",
        "custo": "Gratuito",
        "validade_regra": "Documento legível em PDF sem senha",
        "obrigatorio_para": "todos",
        "url_primaria": "https://servicos.receita.fazenda.gov.br/Servicos/CPF/ConsultaSituacao/ConsultaPublica.asp",
        "label_url_primaria": "Emitir Comprovante CPF (Receita)",
        "url_secundaria": "https://www.gov.br/pt-br/servicos/emitir-certidao-de-antecedentes-criminais",
        "label_url_secundaria": "Portal Gov.br (Serviços Digitais)",
        "resumo": "Frente e verso do RG (ou Carteira de Identidade Nacional — CIN) e comprovante de CPF digitalizados em PDF único e legível.",
        "como_obter": (
            "Digitalize frente e verso do seu RG/CIN físico em boa resolução (200 a 300 DPI) ou exporte pelo app Gov.br. "
            "Mesmo que o número do CPF já conste no RG/CIN, recomenda-se fortemente emitir gratuitamente o Comprovante de Situação "
            "Cadastral no CPF no site da Receita Federal e unir ambos em um único PDF."
        ),
        "alerta": "ATENÇÃO: PDFs exportados de alguns apps vêm protegidos por senha. Abra o PDF em uma janela anônima para confirmar que abre sem senha (Art. 2º, 'b' do Edital de Convocação elimina PDFs com senha).",
    },
    {
        "id": "is_quitacao_eleitoral",
        "alinea": "Alínea b",
        "titulo": "Certidão de Quitação Eleitoral",
        "orgao": "Tribunal Superior Eleitoral (TSE)",
        "esfera": "Federal / Eleitoral",
        "canal": "ONLINE",
        "custo": "Gratuito",
        "validade_regra": "Emitir até 90 dias antes do envio",
        "obrigatorio_para": "todos",
        "url_primaria": "https://www.tse.jus.br/servicos-eleitorais/autoatendimento-eleitoral",
        "label_url_primaria": "Autoatendimento Eleitoral (TSE)",
        "url_secundaria": None,
        "label_url_secundaria": None,
        "resumo": "Comprova plenitude do gozo dos direitos políticos e regularidade de comparecimento/justificativa eleitoral.",
        "como_obter": (
            "Acesse o Autoatendimento Eleitoral do TSE → clique em 'Certidões' → selecione 'Certidão de quitação eleitoral'. "
            "Preencha nome completo, CPF/título, data de nascimento e filiação exatamente como cadastrados na Justiça Eleitoral. "
            "O PDF é gerado na hora com código de validação."
        ),
        "alerta": "Não confunda Quitação Eleitoral (Alínea b) com Certidão de Crimes Eleitorais (Alínea i) — são duas certidões distintas emitidas no mesmo portal do TSE.",
    },
    {
        "id": "is_crimes_eleitorais",
        "alinea": "Alínea i",
        "titulo": "Certidão Negativa de Crimes Eleitorais (Domicílios dos últimos 2 anos)",
        "orgao": "Tribunal Superior Eleitoral (TSE / TREs)",
        "esfera": "Federal / Eleitoral",
        "canal": "ONLINE",
        "custo": "Gratuito",
        "validade_regra": "Emitir até 90 dias antes do envio",
        "obrigatorio_para": "todos",
        "url_primaria": "https://www.tse.jus.br/servicos-eleitorais/autoatendimento-eleitoral",
        "label_url_primaria": "Emitir Certidão Crimes Eleitorais (TSE)",
        "url_secundaria": None,
        "label_url_secundaria": None,
        "resumo": "Atesta a inexistência de condenação criminal eleitoral nos domicílios eleitorais dos últimos 2 (dois) anos.",
        "como_obter": (
            "No Autoatendimento Eleitoral do TSE → 'Certidões' → selecione 'Certidão de crimes eleitorais'. "
            "A base do TSE é nacional e integrada com os TREs (RN, CE, PB, PE e demais estados). Caso tenha transferido "
            "seu título nos últimos 2 anos e haja exigência complementar, você também pode validar pelo portal do TRE anterior."
        ),
        "alerta": "Confira se o nome dos pais no cadastro eleitoral não possui divergência de grafia/casamento com o RG atual.",
    },
    {
        "id": "is_quitacao_militar",
        "alinea": "Alínea c",
        "titulo": "Prova de Quitação com as Obrigações Militares (Sexo Masculino)",
        "orgao": "Forças Armadas (Exército / Marinha / Aeronáutica)",
        "esfera": "Federal / Militar",
        "canal": "ONLINE",
        "custo": "Gratuito (2ª via online Gov.br)",
        "validade_regra": "Documento permanente legível em PDF",
        "obrigatorio_para": "masculino",
        "url_primaria": "https://alistamento.eb.mil.br/",
        "label_url_primaria": "Portal Alistamento / CDI Online (EB)",
        "url_secundaria": None,
        "label_url_secundaria": None,
        "resumo": "Certificado de Reservista (1ª ou 2ª categoria), Certificado de Dispensa de Incorporação (CDI), Carta Patente ou Certidão de Situação Militar.",
        "como_obter": (
            "Digitalize frente e verso do seu Certificado de Reservista ou CDI físico. Caso tenha perdido a via física, "
            "acesse 'alistamento.eb.mil.br' com sua conta Gov.br → 'Certificados Militares' para baixar o CDI digital com QR Code. "
            "Militares da ativa podem apresentar declaração/certidão oficial da respectiva Força ou Corporação."
        ),
        "alerta": "Exigido exclusivamente para candidatos do sexo masculino (de 18 a 45 anos nos termos da Lei do Serviço Militar).",
    },
    {
        "id": "is_trf5_civel_criminal",
        "alinea": "Alínea e",
        "titulo": "Certidões Negativas Cível e Criminal da Justiça Federal (1º e 2º Graus)",
        "orgao": "Tribunal Regional Federal da 5ª Região (TRF5 — RN, CE, PB, PE, AL e SE)",
        "esfera": "Federal / Judicial",
        "canal": "ONLINE",
        "custo": "Gratuito",
        "validade_regra": "Emitir até 90 dias antes do envio (validade padrão: 90 dias)",
        "obrigatorio_para": "todos",
        "url_primaria": "https://certidoes.trf5.jus.br/",
        "label_url_primaria": "Portal de Certidões Regionais TRF5",
        "url_secundaria": "https://www.cjf.jus.br/",
        "label_url_secundaria": "Portal CJF (Outros TRFs)",
        "resumo": "Certidões negativas Cível e Criminal abrangendo 1º e 2º graus da Justiça Federal nos locais de residência dos últimos 5 anos.",
        "como_obter": (
            "VANTAGEM REGIONAL: Os estados do RN, CE, PB e PE pertencem todos ao TRF da 5ª Região! Acesse 'certidoes.trf5.jus.br' "
            "e emita DUAS certidões regionais unificadas (Abrangência: Regional — TRF5 + todas as Seções Judiciárias vinculadas): "
            "1) Certidão Cível; e 2) Certidão Criminal (e, por cautela adicional, a Eleitoral/Fins Gerais se disponível). "
            "Se residiu fora da 5ª Região nos últimos 5 anos (ex.: BA/TRF1, SP/TRF3, DF/TRF1), emita também no TRF correspondente ou no portal unificado do CJF."
        ),
        "alerta": "Emita separadamente a Cível e a Criminal (ou a unificada Cível+Criminal caso o sistema gere consolidada) e junte no PDF da Alínea 'e'.",
    },
    {
        "id": "is_policia_federal_sinic",
        "alinea": "Alínea g",
        "titulo": "Certidão de Antecedentes Criminais da Polícia Federal (SINIC)",
        "orgao": "Polícia Federal (Departamento de Polícia Federal — DPF)",
        "esfera": "Federal / Policial",
        "canal": "ONLINE",
        "custo": "Gratuito",
        "validade_regra": "Validade impressa de 90 dias (respeitar prazo menor)",
        "obrigatorio_para": "todos",
        "url_primaria": "https://www.gov.br/pt-br/servicos/emitir-certidao-de-antecedentes-criminais",
        "label_url_primaria": "Emitir Antecedentes PF (Gov.br)",
        "url_secundaria": "https://servicos.pf.gov.br/epol-sinic-publico/",
        "label_url_secundaria": "Acesso Direto ePol / SINIC PF",
        "resumo": "Certidão nacional de antecedentes criminais expedida pelo Sistema Nacional de Informações Criminais (SINIC) da Polícia Federal.",
        "como_obter": (
            "Acesse o serviço da Polícia Federal via Gov.br ou diretamente no ePol-SINIC, preencha nome completo, filiação, "
            "nacionalidade, naturalidade, RG, passaporte (opcional), data de nascimento e CPF, e clique em Emitir. O PDF sai imediatamente."
        ),
        "alerta": "Embora a alínea 'g' mencione até 6 meses, a certidão da PF traz validade própria de 90 dias impressa no rodapé — pelo item 17.4, ela PRECISA estar dentro dos 90 dias na data do upload.",
    },
    {
        "id": "is_stm_militar_uniao",
        "alinea": "Alíneas e / h",
        "titulo": "Certidão Negativa da Justiça Militar da União (Federal)",
        "orgao": "Superior Tribunal Militar (STM)",
        "esfera": "Federal / Militar",
        "canal": "ONLINE",
        "custo": "Gratuito",
        "validade_regra": "Validade impressa de 90 dias",
        "obrigatorio_para": "todos",
        "url_primaria": "https://www.stm.jus.br/servicos-ao-cidadao/atendimentoaocidadao/certidao-negativa?view=default",
        "label_url_primaria": "Emitir Certidão Negativa STM",
        "url_secundaria": "https://www.stm.jus.br/",
        "label_url_secundaria": "Portal Institucional STM",
        "resumo": "Comprova ausência de ações penais militares federais perante as Auditorias Militares da União e o STM (obrigatória mesmo para civis e mulheres).",
        "como_obter": (
            "Acesse a página de Certidão Negativa do STM, informe nome completo (sem abreviações), CPF, data de nascimento e "
            "nome completo da mãe, resolva a verificação da página e baixe o PDF assinado digitalmente."
        ),
        "alerta": "Esta certidão cobre a Justiça Militar FEDERAL. Você também precisa emitir a certidão da Justiça Militar ESTADUAL (Auditoria Militar do TJ de cada estado onde morou nos últimos 5 anos).",
    },
    {
        "id": "is_vep_seeu_nacional",
        "alinea": "Alínea f",
        "titulo": "Certidão de Antecedentes / Execução Penal (VEP / SEEU-CNJ)",
        "orgao": "Vara de Execuções Penais — Emitida via Tribunal de Justiça Estadual (Base SEEU/CNJ)",
        "esfera": "Nacional / Estadual",
        "canal": "ONLINE",
        "custo": "Gratuito",
        "validade_regra": "Emitir até 90 dias antes do envio",
        "obrigatorio_para": "todos",
        "url_primaria": "https://certidoes.tjrn.jus.br/",
        "label_url_primaria": "Certidões TJRN (Web)",
        "url_secundaria": "https://certidoesunificadas.app.tjpe.jus.br/",
        "label_url_secundaria": "Certidões Unificadas TJPE",
        "resumo": "Certidão negativa de execução penal integrada à base do SEEU/CNJ, obtida diretamente no portal de certidões do Tribunal de Justiça do seu estado.",
        "como_obter": (
            "ATENÇÃO: NÃO tente fazer login em 'seeu.pje.jus.br' (aquela tela é restrita a juízes, servidores e advogados — o cidadão comum não emite certidão lá!). "
            "As bases do SEEU alimentam diretamente os sistemas de certidões dos Tribunais de Justiça: emita a Certidão Negativa Criminal / Execução Penal "
            "no TJ do(s) estado(s) onde residiu nos últimos 5 anos (RN: certidoes.tjrn.jus.br ou app Justiç@RN; CE: SIRECE/TJCE; PB: CERTO/TJPB; PE: Certidões Unificadas TJPE)."
        ),
        "alerta": "Se o portal do seu TJ oferecer uma opção específica de 'Execução Penal' separada da 'Criminal Geral', baixe ambas e junte no mesmo PDF (sem senha).",
    },
    {
        "id": "is_decl_inidoneidade_k",
        "alinea": "Alínea k",
        "titulo": "Declaração de Não Cumprimento de Sanção por Inidoneidade (+ Consulta CGU/TCU opcional)",
        "orgao": "Próprio Candidato (apoio gratuito: Certidão Consolidada CGU/TCU)",
        "esfera": "Declaração Pessoal",
        "canal": "ONLINE",
        "custo": "Gratuito",
        "validade_regra": "Datada no período de envio (jan/2027)",
        "obrigatorio_para": "todos",
        "url_primaria": "https://certidoes.cgu.gov.br/",
        "label_url_primaria": "Emitir Certidão CGU/CEIS (Opcional)",
        "url_secundaria": "https://assinador.iti.br/",
        "label_url_secundaria": "Assinador Digital Gov.br",
        "resumo": "Declaração assinada pelo candidato informando se cumpre ou não sanção por inidoneidade em qualquer esfera (federal, estadual, municipal ou distrital).",
        "como_obter": (
            "Utilize a aba 'Gerador de Declarações' aqui neste módulo para gerar o texto exato da Alínea 'k', assine gratuitamente "
            "pelo Assinador Gov.br (ou imprima, assine igual ao RG e digitalize em PDF). Dica de ouro: gere também gratuitamente a "
            "Certidão Negativa Correcional da CGU (CEIS/CNEP) em 'certidoes.cgu.gov.br' e anexe na segunda página do mesmo PDF como prova documental extra."
        ),
        "alerta": "Verifique após assinar no Gov.br se o PDF final abre diretamente sem pedir senha.",
    },
    {
        "id": "is_decl_inquerito_acao_l",
        "alinea": "Alínea l",
        "titulo": "Declaração sobre Inquérito Policial, Transação Penal e Ação Penal",
        "orgao": "Próprio Candidato",
        "esfera": "Declaração Pessoal",
        "canal": "ONLINE",
        "custo": "Gratuito",
        "validade_regra": "Datada no período de envio (jan/2027)",
        "obrigatorio_para": "todos",
        "url_primaria": "https://assinador.iti.br/",
        "label_url_primaria": "Assinar PDF via Gov.br",
        "url_secundaria": None,
        "label_url_secundaria": None,
        "resumo": "Declaração informando que não responde/respondeu a inquérito policial (estadual, federal ou militar), transação em juizado especial ou ação penal em curso (ou declarando eventual ocorrência com certidão explicativa).",
        "como_obter": (
            "Gere o modelo fiel à Alínea 'l' na aba 'Gerador de Declarações' deste painel, assine via Gov.br ou de próprio punho e salve em PDF. "
            "IMPORTANTE: Se você JÁ respondeu a BO/TCO/Inquérito arquivado, transação penal ou ação, NÃO assine declaração negativa falsa — "
            "use o Modelo com Ressalva Transparente do nosso gerador e anexe junto a Certidão Narrativa (Objeto e Pé) comprovando o arquivamento ou situação atual."
        ),
        "alerta": "Omitir fato passado descoberto pela SEAP elimina por quebra de idoneidade/falsidade; declarar com transparência protege seu direito constitucional (Tema 22 do STF).",
    },
    {
        "id": "is_decl_residencias_5anos_m",
        "alinea": "Alínea m",
        "titulo": "Declaração de Cidades de Residência nos Últimos 5 Anos (2022–2027)",
        "orgao": "Próprio Candidato",
        "esfera": "Declaração Pessoal",
        "canal": "ONLINE",
        "custo": "Gratuito",
        "validade_regra": "Cobrindo jan/2022 até jan/2027",
        "obrigatorio_para": "todos",
        "url_primaria": "https://assinador.iti.br/",
        "label_url_primaria": "Assinar PDF via Gov.br",
        "url_secundaria": None,
        "label_url_secundaria": None,
        "resumo": "Declaração assinada listando todas as cidades/UFs (e respectivos períodos/endereços) onde o candidato reside e residiu nos últimos 5 anos.",
        "como_obter": (
            "Gere a tabela cronológica completa na aba 'Gerador de Declarações' informando cada cidade/UF onde morou de janeiro/2022 até janeiro/2027. "
            "ATENÇÃO: Toda cidade/estado declarada aqui DEVE ter as respectivas certidões estaduais e de distribuição/protesto anexadas nas alíneas 'd', 'e', 'g' e 'j'!"
        ),
        "alerta": "Não deixe lacunas temporais entre 2022 e 2027 e garanta 100% de coerência entre esta declaração, o formulário online da Avalia e as certidões anexadas.",
    },
]


# Mapeamento completo e minucioso dos 4 estados solicitados: RN, CE, PB e PE
DADOS_ESTADOS_IS = {
    "RN": {
        "uf": "RN",
        "nome": "Rio Grande do Norte",
        "capital": "Natal",
        "principais_polos": "Natal, Parnamirim, Mossoró, Caicó, Pau dos Ferros, Macaíba, São Gonçalo do Amarante",
        "trf": "TRF da 5ª Região (JFRN)",
        "validade_critica": "Certidões do TJRN costumam ter validade de 30 a 90 dias conforme tipo; emita preferencialmente em janeiro/2027.",
        "resumo_peculiaridades": [
            "EXTINÇÃO DO ATESTADO NO ITEP/PCRN: No RN, nem a Polícia Científica (antigo ITEP-RN — Portaria nº 013/2018) nem a Polícia Civil (PCRN — Portaria nº 011/2014) emitem mais Atestado de Antecedentes Criminais para fins civis. A atribuição estadual foi unificada no TJRN (Portaria Conjunta nº 25/2024).",
            "DECLARAÇÃO NOMINAL ONLINE NA PCRN (SISCERT): A Polícia Civil do RN disponibiliza emissão imediata e gratuita em 'sinf2.policiacivil.rn.gov.br/siscert/Home/index' de Declaração Nominal em PDF atestando que não expede antecedentes e remetendo ao TJRN/JFRN.",
            "OFÍCIO OFICIAL DO ITEP/PCIRN PARA DOWNLOAD: Disponibilizamos abaixo neste guia o PDF oficial do Ofício Circular nº 23/2026 da Polícia Científica do RN (citando a Portaria nº 013/2018-GDG-ITEP) para você anexar diretamente na Alínea 'j' junto com a certidão do TJRN.",
            "APLICATIVO OBRIGATÓRIO NO TJRN: O TJRN centralizou a emissão gratuita de certidões externas (Cível, Criminal, Execução Penal, Auditoria Militar e Interdição/Tutela) no aplicativo oficial 'Justiç@RN' (Android e iOS).",
            "PROTESTO DE TÍTULOS (5 ANOS): Consulta gratuita da CENPROT não vale como certidão! Solicite a Certidão Negativa de Protesto (5 anos) assinada digitalmente via CENPROT ou na central dos Cartórios de Protesto do RN (cartoriosdeprotestorn.com.br) cobrindo todos os tabelionatos da sua cidade.",
        ],
        "documentos": [
            {
                "id": "rn_tjrn_civel_criminal_vep",
                "alinea": "Alíneas d, e, f",
                "titulo": "[RN] Certidões Negativas Cível, Criminal, Execução Penal e Interdição/Tutela — TJRN",
                "orgao": "Tribunal de Justiça do Rio Grande do Norte (Portal Web TJRN / App Justiç@RN)",
                "canal": "ONLINE / APP",
                "custo": "Gratuito",
                "validade_regra": "Verificar validade impressa (emitir em jan/2027)",
                "url_primaria": "https://certidoes.tjrn.jus.br/",
                "label_url_primaria": "Portal Web de Certidões TJRN",
                "url_secundaria": "https://play.google.com/store/search?q=Justi%C3%A7%40RN%20TJRN&c=apps",
                "label_url_secundaria": "App Justiç@RN (Google Play)",
                "resumo": "Certidões estaduais de distribuição Cível, Criminal, Execução Penal (VEP/SEEU) e Interdição/Tutela/Curatela (1º e 2º Graus).",
                "como_obter": (
                    "1) Acesse pelo navegador 'certidoes.tjrn.jus.br' OU baixe gratuitamente o aplicativo oficial 'Justiç@RN' (Android/iOS).\n"
                    "2) Solicite e baixe em PDF as certidões de natureza: Cível Geral, Criminal Geral, Execução Penal (para a Alínea 'f') e Interdição/Tutela/Falência (para a Alínea 'd').\n"
                    "3) Caso o app apresente instabilidade ou ocorra homônimo, acione a Central Agile do TJRN ('agile.tjrn.jus.br' ou tel. (84) 3673-8390) com antecedência."
                ),
                "alerta": "Como no RN o antigo ITEP deixou de emitir atestado policial, você também utilizará a Certidão de Antecedentes Criminais do TJRN (junto com nota explicativa ou certidão unificada) para suprir a comprovação estadual do RN.",
            },
            {
                "id": "rn_auditoria_militar_pmrn",
                "alinea": "Alíneas e, g, h",
                "titulo": "[RN] Certidão Negativa da Justiça Militar Estadual (Auditoria Militar TJRN) / PMRN",
                "orgao": "Auditoria Militar do Estado do RN (TJRN) / Corregedoria PMRN",
                "canal": "APP / HÍBRIDO",
                "custo": "Gratuito",
                "validade_regra": "Emitir em jan/2027 (≤ 90 dias)",
                "url_primaria": "https://www.tjrn.jus.br/",
                "label_url_primaria": "TJRN / App Justiç@RN (Auditoria Militar)",
                "url_secundaria": "http://www.pm.rn.gov.br/",
                "label_url_secundaria": "Portal PMRN (Militares/Ex-Militares)",
                "resumo": "Comprova ausência de processos criminais militares estaduais no RN (Auditoria Militar) e situação disciplinar para militares/ex-militares.",
                "como_obter": (
                    "• PARA CANDIDATOS CIVIS: A Polícia Militar do RN (PMRN) não mantém banco de antecedentes criminais de cidadãos civis. "
                    "Emita em 'certidoes.tjrn.jus.br' (ou app 'Justiç@RN') a Certidão Negativa de Antecedentes Criminais do TJRN (que contempla "
                    "explicitamente as ações da Vara da Auditoria Militar Estadual) e some à sua Declaração da Alínea 'l'.\n"
                    "• SOLICITAÇÃO NOMINAL OPCIONAL À PMRN (BLINDAGEM EXTRA PARA CIVIS): Caso queira anexar também um documento oficial nominal da própria PMRN "
                    "atestando que não há emissão para civis, envie e-mail para 'comandogeral@pm.rn.gov.br' anexando cópia legível do RG (frente e verso) e CPF "
                    "(use o modelo pronto na aba 'Gerador de Declarações' → subaba 'Requerimento PMRN'). A PMRN costuma responder via SEI com Certidão oficial em PDF.\n"
                    "• PARA MILITARES OU EX-MILITARES ESTADUAIS DO RN: Além da certidão da Auditoria Militar do TJRN, solicite na Diretoria de Pessoal (DP) / "
                    "Corregedoria da PMRN (Quartel do Comando Geral, Av. Rodrigues Alves, Tirol, Natal/RN) sua Certidão Negativa Disciplinar/Funcional."
                ),
                "alerta": "Não esqueça de anexar conjuntamente a certidão federal do STM (Justiça Militar da União) na Alínea 'h'.",
            },
            {
                "id": "rn_itep_pcrn_unificacao",
                "alinea": "Alíneas g, j",
                "titulo": "[RN] Polícia Civil (SISCERT), Polícia Científica (Portaria 013/2018 ITEP) e TJRN",
                "orgao": "PCRN (SISCERT) • Polícia Científica/ITEP-RN (Ofício 23/2026) • TJRN",
                "canal": "100% ONLINE + PDF OFICIAL",
                "custo": "Gratuito",
                "validade_regra": "Emitir em jan/2027 (SISCERT sai na hora)",
                "url_primaria": "https://sinf2.policiacivil.rn.gov.br/siscert/Home/index",
                "label_url_primaria": "Emitir Declaração Nominal PCRN (SISCERT)",
                "url_secundaria": "https://www.pci.rn.gov.br/",
                "label_url_secundaria": "Portal Polícia Científica RN (antigo ITEP)",
                "resumo": "No RN, a PCRN emite Declaração Nominal imediata no SISCERT e a Polícia Científica disponibilizou Ofício Circular oficial citando a Portaria nº 013/2018-GDG-ITEP.",
                "como_obter": (
                    "1) POLÍCIA CIVIL RN (ALÍNEA 'g'): Acesse o sistema SISCERT da PCRN ('sinf2.policiacivil.rn.gov.br/siscert/Home/index'), informe seu Nome e CPF e baixe na hora a Declaração Nominal oficial (Portaria Normativa nº 011/2014-GDG/PCRN) com código verificador.\n"
                    "2) POLÍCIA CIENTÍFICA / ANTIGO ITEP-RN (ALÍNEA 'j'): Baixe diretamente aqui no módulo o PDF oficial do Ofício Circular nº 23/2026 (SEI 03910007.004724/2026-81), que transcreve a Portaria nº 013/2018-GDG-ITEP e a Portaria Conjunta nº 25/2024 do TJRN.\n"
                    "3) COMO MONTAR OS PDFs NO UPLOAD DA AVALIA:\n"
                    "• Alínea 'g': mescle Polícia Federal (SINIC) + Declaração SISCERT (PCRN) + Certidão Criminal/Auditoria Militar do TJRN (+ Certidão SEI da PMRN, se desejar).\n"
                    "• Alínea 'j': mescle o Ofício Circular nº 23/2026 da PCIRN/ITEP (disponível para download abaixo) + a Certidão Negativa de Antecedentes Criminais do TJRN."
                ),
                "alerta": "Não pague sites terceiros: tanto a Declaração da PCRN no SISCERT quanto a Certidão do TJRN e o Ofício Circular do ITEP/PCIRN são 100% gratuitos.",
            },
            {
                "id": "rn_protesto_interdicao_extrajudicial",
                "alinea": "Alínea d",
                "titulo": "[RN] Certidão Negativa de Protesto de Títulos (5 Anos) e Registro Civil (Interdição/Tutela)",
                "orgao": "Tabelionatos de Protesto do RN (IEPTB-RN / CENPROT) e 1º Ofício de Registro Civil",
                "canal": "ONLINE OU CARTÓRIO",
                "custo": "Pago (Emolumentos de Cartório)",
                "validade_regra": "Abrangência de 5 anos • Emitir até 90 dias do envio",
                "url_primaria": "https://www.cartoriosdeprotestorn.com.br/",
                "label_url_primaria": "Central de Protesto RN (IEPTB-RN)",
                "url_secundaria": "https://www.pesquisaprotesto.com.br/",
                "label_url_secundaria": "CENPROT Nacional (Pedido de Certidão PDF)",
                "resumo": "Certidão negativa dos Tabelionatos de Protesto de cada cidade do RN onde morou nos últimos 5 anos (abrangência mínima de 5 anos).",
                "como_obter": (
                    "• PROTESTO DE TÍTULOS (OBRIGATÓRIO EM CARTÓRIO): A 'consulta gratuita' da CENPROT NÃO tem valor de certidão oficial! "
                    "Solicite a 'Certidão Negativa de Protesto' (período de 5 anos) em formato digital PDF assinado com ICP-Brasil pela CENPROT ('pesquisaprotesto.com.br') "
                    "ou presencialmente nos cartórios de protesto de cada cidade do RN onde residiu (em Natal, certifique-se de cobrir todos os tabelionatos de protesto da capital via pedido unificado).\n"
                    "• INTERDIÇÃO E TUTELA: Emita a certidão judicial gratuita pelo app 'Justiç@RN' (TJRN). Caso queira blindagem máxima também na esfera extrajudicial, o registro civil de interdições/tutelas (Livro E) fica no Cartório do 1º Ofício de Registro Civil das Pessoas Naturais de cada comarca (ex.: 1º Ofício de Notas e Registro Civil de Natal, Mossoró, Caicó ou Pau dos Ferros)."
                ),
                "alerta": "Certidões digitais de cartório levam de 1 a 5 dias úteis após a compensação do pagamento/PIX. Peça logo no início de janeiro!",
            },
        ],
    },
    "CE": {
        "uf": "CE",
        "nome": "Ceará",
        "capital": "Fortaleza",
        "principais_polos": "Fortaleza, Caucaia, Maracanaú, Juazeiro do Norte, Sobral, Crato, Iguatu, Quixadá, Aracati",
        "trf": "TRF da 5ª Região (JFCE)",
        "validade_critica": "Certidões do TJCE (SIRECE) e SSPDS/PEFOCE costumam valer por 90 dias (confira sempre a data impressa no rodapé).",
        "resumo_peculiaridades": [
            "EXIGÊNCIA DE RG DO CEARÁ NA SSPDS/PEFOCE: O portal online de Atestado de Antecedentes da SSPDS/PEFOCE emite na hora APENAS para quem possui RG/CIN expedido no Ceará. Quem morou no CE com RG de outro estado precisa ir presencialmente à PEFOCE / Vapt Vupt!",
            "SISTEMA SIRECE DO TJCE: Emite gratuitamente certidões Cível, Criminal, Execução Penal, Auditoria Militar e Interdição/Tutela, mas em caso de homônimo entra em fila manual de análise (2 a 5 dias úteis).",
            "CGD-CE (CONTROLADORIA GERAL DE DISCIPLINA): O Ceará possui órgão correcional único (CGD) para PMCE, PCCE, PEFOCE e Polícia Penal-CE, com emissão de Certidão Negativa Disciplinar para servidores/ex-servidores da segurança.",
            "DISTRIBUIDOR DE PROTESTO EM FORTALEZA: Em Fortaleza, o Ofício de Distribuição (Cartório Ossian Araripe) / IEPTB-CE / CENPROT centraliza a busca dos tabelionatos de protesto da capital.",
        ],
        "documentos": [
            {
                "id": "ce_tjce_sirece",
                "alinea": "Alíneas d, e, f, h",
                "titulo": "[CE] Certidões Negativas Cível, Criminal, Execução Penal, Interdição/Tutela e Auditoria Militar — TJCE (SIRECE)",
                "orgao": "Tribunal de Justiça do Estado do Ceará (TJCE — Sistema SIRECE)",
                "canal": "ONLINE",
                "custo": "Gratuito",
                "validade_regra": "Geralmente 90 dias (conferir rodapé)",
                "url_primaria": "https://www.tjce.jus.br/certidoes/",
                "label_url_primaria": "Portal de Certidões TJCE (SIRECE)",
                "url_secundaria": None,
                "label_url_secundaria": None,
                "resumo": "Emissão oficial de certidões judiciais de 1º e 2º graus do Ceará (Cível, Criminal, Execução Penal, Falência/Interdição/Tutela e Justiça Militar Estadual).",
                "como_obter": (
                    "1) Acesse 'www.tjce.jus.br/certidoes/' e entre no sistema SIRECE (1º Grau e 2º Grau).\n"
                    "2) Solicite cada modalidade exigida pelo edital: Cível (incluindo Interdição/Tutela), Criminal, Execução Penal e Auditoria Militar Estadual.\n"
                    "3) Informe um e-mail válido: o SIRECE disponibiliza o PDF imediatamente quando não há homônimos ou envia o link de download por e-mail após conferência do servidor."
                ),
                "alerta": "Emita tanto 1º Grau quanto 2º Grau no portal do TJCE e junte os PDFs sem senha.",
            },
            {
                "id": "ce_sspds_pefoce_antecedentes",
                "alinea": "Alíneas g, j",
                "titulo": "[CE] Atestado de Antecedentes Criminais — SSPDS-CE / PEFOCE (Polícia Civil e Instituto de Identificação)",
                "orgao": "Secretaria da Segurança Pública e Defesa Social (SSPDS-CE) / PEFOCE (CIHPB)",
                "canal": "ONLINE (RG-CE) / PRESENCIAL",
                "custo": "Gratuito online",
                "validade_regra": "Validade impressa de 90 dias",
                "url_primaria": "https://sistemas.sspds.ce.gov.br/AtestadoAntecedentes/",
                "label_url_primaria": "Emitir Atestado SSPDS / PEFOCE-CE",
                "url_secundaria": "https://www.pefoce.ce.gov.br/",
                "label_url_secundaria": "Portal PEFOCE (Postos Presenciais)",
                "resumo": "Atestado oficial emitido pela Coordenadoria de Identificação Humana e Perícias Biométricas (CIHPB/PEFOCE), suprindo Polícia Civil e Instituto de Identificação no Ceará.",
                "como_obter": (
                    "• SE VOCÊ TEM RG EMITIDO NO CEARÁ (SSPDS/CE): Acesse 'sistemas.sspds.ce.gov.br/AtestadoAntecedentes/', digite o número do RG-CE, CPF e data de nascimento e baixe o PDF na hora.\n"
                    "• SE VOCÊ MOROU NO CEARÁ MAS SEU RG É DE OUTRO ESTADO (RN, PB, PE, etc.): O sistema online recusará o número do RG de fora! Você deverá solicitar presencialmente mediante agendamento em uma unidade do Vapt Vupt (Fortaleza: Antônio Bezerra, Messejana, Papicu; Juazeiro do Norte; Sobral) ou diretamente na sede da CIHPB/PEFOCE em Fortaleza levando RG original, CPF e comprovante."
                ),
                "alerta": "Se você morou no Ceará sem RG-CE, programe essa ida ou solicitação junto à PEFOCE imediatamente, pois não sai online!",
            },
            {
                "id": "ce_pmce_cgd",
                "alinea": "Alínea g",
                "titulo": "[CE] Certidão Militar / Disciplinar — Auditoria Militar TJCE e CGD-CE (PMCE)",
                "orgao": "Vara da Auditoria Militar (TJCE) / Controladoria Geral de Disciplina (CGD-CE)",
                "canal": "ONLINE",
                "custo": "Gratuito",
                "validade_regra": "Emitir até 90 dias do envio",
                "url_primaria": "https://www.ce.gov.br/cgd/",
                "label_url_primaria": "Portal CGD-CE (Antecedentes Disciplinares)",
                "url_secundaria": "https://www.tjce.jus.br/certidoes/",
                "label_url_secundaria": "Auditoria Militar Estadual (TJCE)",
                "resumo": "Comprovação perante a esfera militar estadual do Ceará para civis (via Auditoria Militar/TJCE) e militares/policiais (via CGD-CE).",
                "como_obter": (
                    "• CANDIDATOS CIVIS: A PMCE não expede atestado criminal de civis; utilize a Certidão Negativa da Auditoria Militar Estadual emitida pelo SIRECE/TJCE somada à Declaração da Alínea 'l'.\n"
                    "• MILITARES, EX-MILITARES OU SERVIDORES DA SEGURANÇA DO CEARÁ: Emita gratuitamente no site da CGD-CE ('ce.gov.br/cgd' → Certidão de Antecedentes Disciplinares / SISPROC) sua certidão correcional negativa, além de certidão funcional na PMCE se aplicável."
                ),
                "alerta": "Se já integrou PMCE, CBMCE, PCCE, PEFOCE ou SAP-CE, a certidão da CGD-CE é indispensável.",
            },
            {
                "id": "ce_protesto_interdicao_cartorios",
                "alinea": "Alínea d",
                "titulo": "[CE] Certidão Negativa de Protesto de Títulos (5 Anos) e Registro Civil (Interdição/Tutela)",
                "orgao": "IEPTB-CE / CENPROT / Cartório Distribuidor Ossian Araripe (Fortaleza) e Cartórios do Interior",
                "canal": "ONLINE OU CARTÓRIO",
                "custo": "Pago (Emolumentos de Cartório)",
                "validade_regra": "Abrangência de 5 anos • Emitir até 90 dias do envio",
                "url_primaria": "https://www.pesquisaprotesto.com.br/",
                "label_url_primaria": "Solicitar Certidão Digital (CENPROT)",
                "url_secundaria": "https://www.ieptbce.com.br/",
                "label_url_secundaria": "Portal IEPTB-CE (Protesto Ceará)",
                "resumo": "Certidão negativa de protestos abrangendo 5 anos de cada município cearense onde o candidato residiu.",
                "como_obter": (
                    "• EM FORTALEZA: Você pode pedir a Certidão Digital de 5 anos pela CENPROT ('pesquisaprotesto.com.br') ou diretamente pelo Ofício de Distribuição de Protestos de Fortaleza (Cartório Ossian Araripe — Rua Major Facundo, Centro), que distribui e certifica os protestos da capital.\n"
                    "• NO INTERIOR DO CEARÁ (Caucaia, Maracanaú, Juazeiro, Sobral, etc.): Solicite a certidão de 5 anos de TODOS os tabelionatos de protesto da respectiva comarca via CENPROT ou presencialmente no cartório local.\n"
                    "• INTERDIÇÃO E TUTELA: Emita a judicial gratuita no SIRECE/TJCE; caso deseje complementar com a extrajudicial (Livro E), solicite no Cartório do 1º Ofício de Registro Civil da comarca."
                ),
                "alerta": "Nunca envie captura de tela da pesquisa gratuita da CENPROT; peça a Certidão Negativa oficial em PDF assinado digitalmente.",
            },
        ],
    },
    "PB": {
        "uf": "PB",
        "nome": "Paraíba",
        "capital": "João Pessoa",
        "principais_polos": "João Pessoa, Campina Grande, Santa Rita, Bayeux, Cabedelo, Patos, Sousa, Cajazeiras, Guarabira",
        "trf": "TRF da 5ª Região (JFPB)",
        "validade_critica": "ALERTA MÁXIMO: Certidões do TJPB (Sistema CERTO) costumam estampar validade de APENAS 30 DIAS! Emita somente em janeiro/2027 (dentro de 30 dias do seu upload)!",
        "resumo_peculiaridades": [
            "VALIDADE CURTA DE 30 DIAS NO TJPB: Diferente de tribunais que dão 60 ou 90 dias, o Sistema CERTO do TJPB geralmente imprime validade de 30 dias na certidão. Pelo subitem 17.4 do Edital PPRN, vale o prazo constante na certidão — emita em JANEIRO/2027!",
            "SISTEMA CERTO UNIFICADO (TJPB): Muito prático e gratuito — emite online Cível, Criminal, Execução Penal, Falência/Interdição e Auditoria Militar Estadual.",
            "ANTECEDENTES IPC / POLÍCIA CIVIL DA PARAÍBA: Quando não liberado online (especialmente para quem não tem RG emitido na Paraíba ou possui homônimo), deve ser requerido nos postos do IPC nas Casas da Cidadania (com taxa estadual e prazo de até 72h) ou suporte da GEICC.",
        ],
        "documentos": [
            {
                "id": "pb_tjpb_certo",
                "alinea": "Alíneas d, e, f, h",
                "titulo": "[PB] Certidões Cível, Criminal, Execução Penal, Interdição/Tutela e Auditoria Militar — TJPB (Sistema CERTO)",
                "orgao": "Tribunal de Justiça da Paraíba (TJPB — Sistema CERTO / App TJPB Cidadão)",
                "canal": "ONLINE",
                "custo": "Gratuito",
                "validade_regra": "ATENÇÃO: Validade impressa de 30 DIAS!",
                "url_primaria": "https://app.tjpb.jus.br/certo/",
                "label_url_primaria": "Sistema CERTO — Certidões TJPB",
                "url_secundaria": "https://www.tjpb.jus.br/",
                "label_url_secundaria": "Portal Institucional TJPB",
                "resumo": "Emissão gratuita de 1º e 2º graus das certidões Cível, Criminal, Execução Penal, Interdição/Tutela e Auditoria Militar da Paraíba.",
                "como_obter": (
                    "1) Acesse 'app.tjpb.jus.br/certo/' (ou o aplicativo 'TJPB Cidadão').\n"
                    "2) Solicite individualmente as certidões de natureza: Cível (abrangendo Família/Interdição/Tutela), Criminal, Execução Penal e Auditoria Militar Estadual (1º e 2º graus).\n"
                    "3) Preencha nome, CPF e filiação idênticos ao cadastro da Receita Federal e guarde o protocolo para download imediato do PDF."
                ),
                "alerta": "NÃO emita a certidão do TJPB em dezembro se for enviar o formulário após meados de janeiro! Como a validade impressa costuma ser de 30 dias, emita na semana em que for enviar na Avalia (entre 08/01 e 28/01/2027).",
            },
            {
                "id": "pb_ipc_pcpb_antecedentes",
                "alinea": "Alíneas g, j",
                "titulo": "[PB] Certidão de Antecedentes Criminais — Polícia Civil / Instituto de Polícia Científica (IPC-PB)",
                "orgao": "Instituto de Polícia Científica da Paraíba (IPC / GEICC — PCPB / SESDS-PB)",
                "canal": "HÍBRIDO / CASA DA CIDADANIA",
                "custo": "Gratuito online / Taxa presencial no IPC",
                "validade_regra": "Verificar validade impressa (30 a 90 dias)",
                "url_primaria": "https://www.policiacivil.pb.gov.br/",
                "label_url_primaria": "Portal Polícia Civil / IPC da Paraíba",
                "url_secundaria": None,
                "label_url_secundaria": None,
                "resumo": "Certidão policial e do Instituto de Identificação da Paraíba gerida pela Gerência Operacional de Identificação Civil e Criminal (GEICC/IPC).",
                "como_obter": (
                    "1) Verifique a solicitação digital pelos serviços de Antecedentes Criminais no portal da Polícia Civil / Governo da Paraíba.\n"
                    "2) ATENDIMENTO PRESENCIAL (MUITO COMUM PARA QUEM TEM RG DE OUTRO ESTADO OU PENDÊNCIA CADASTRAL): Compareça a um posto do IPC instalado nas 'Casas da Cidadania' (João Pessoa: Manaíra Shopping, Tambiá, Jaguaribe; Campina Grande; Patos; Sousa; Cajazeiras; Guarabira) levando documento oficial com foto e CPF.\n"
                    "3) Em postos informatizados sai na hora (mediante guia/taxa estadual de serviço do IPC, salvo isenções legais) ou em até 72 horas úteis. Canal institucional de suporte da GEICC: geicc@ssp.pb.gov.br."
                ),
                "alerta": "Candidatos que moraram na Paraíba (ex.: faculdade em João Pessoa, Campina Grande, Patos ou Cajazeiras) e hoje moram em outro estado devem providenciar este documento com antecedência!",
            },
            {
                "id": "pb_pmpb_militar",
                "alinea": "Alínea g",
                "titulo": "[PB] Esfera Militar Estadual na Paraíba — Auditoria Militar (TJPB) e Corregedoria PMPB",
                "orgao": "Auditoria Militar do TJPB / Corregedoria da Polícia Militar da Paraíba (PMPB)",
                "canal": "ONLINE (CIVIS) / PRESENCIAL (MILITARES)",
                "custo": "Gratuito",
                "validade_regra": "Emitir em jan/2027",
                "url_primaria": "https://app.tjpb.jus.br/certo/",
                "label_url_primaria": "Certidão Militar Estadual (CERTO/TJPB)",
                "url_secundaria": "https://www.pm.pb.gov.br/",
                "label_url_secundaria": "Portal Institucional PMPB",
                "resumo": "Comprovação militar estadual na Paraíba para civis (via Auditoria Militar no Sistema CERTO/TJPB) e militares/ex-militares (Corregedoria PMPB).",
                "como_obter": (
                    "• CANDIDATOS CIVIS: Selecione a certidão de natureza Militar / Auditoria Militar no Sistema CERTO do TJPB e associe à Declaração da Alínea 'l'.\n"
                    "• MILITARES OU EX-MILITARES DA PMPB / CBMPB: Solicite adicionalmente certidão negativa disciplinar junto à Corregedoria / Diretoria de Gestão de Pessoas da PMPB (Cabedelo/João Pessoa)."
                ),
                "alerta": "Atenção à validade de 30 dias das certidões geradas no Sistema CERTO do TJPB.",
            },
            {
                "id": "pb_protesto_interdicao_cartorios",
                "alinea": "Alínea d",
                "titulo": "[PB] Certidão Negativa de Protesto de Títulos (5 Anos) e Registro Civil (Interdição/Tutela)",
                "orgao": "Tabelionatos de Protesto da Paraíba / CENPROT e 1º Registro Civil das Pessoas Naturais",
                "canal": "ONLINE OU CARTÓRIO",
                "custo": "Pago (Emolumentos de Cartório)",
                "validade_regra": "Abrangência de 5 anos • Emitir até 90 dias do envio",
                "url_primaria": "https://www.pesquisaprotesto.com.br/",
                "label_url_primaria": "Solicitar Certidão Digital (CENPROT)",
                "url_secundaria": "https://www.registrocivil.org.br/",
                "label_url_secundaria": "Portal Registro Civil Nacional",
                "resumo": "Certidões negativas de protesto (5 anos) de todos os tabelionatos de protesto das cidades paraibanas onde residiu.",
                "como_obter": (
                    "• PROTESTO DE TÍTULOS: Solicite a Certidão Negativa Digital (5 anos) via CENPROT ('pesquisaprotesto.com.br') selecionando TODOS os cartórios de protesto da cidade onde residiu (ex.: em João Pessoa há o 1º e o 2º Tabelionato de Protesto — Solon de Lucena e Toscano de Brito; ambos devem constar!).\n"
                    "• INTERDIÇÃO E TUTELA: Emita gratuitamente a certidão cível/interdição judicial no Sistema CERTO (TJPB). Para cobertura extrajudicial (Livro E) se necessário, o cartório competente é o 1º Registro Civil das Pessoas Naturais da comarca."
                ),
                "alerta": "Se a cidade possui 2 cartórios de protesto e não há distribuidor único local, você deve pedir a certidão dos 2 cartórios e juntar os 2 PDFs em um só arquivo.",
            },
        ],
    },
    "PE": {
        "uf": "PE",
        "nome": "Pernambuco",
        "capital": "Recife",
        "principais_polos": "Recife, Jaboatão dos Guararapes, Olinda, Paulista, Caruaru, Petrolina, Garanhuns, Vitória de Santo Antão, Goiana",
        "trf": "TRF da 5ª Região (JFPE)",
        "validade_critica": "Certidões do TJPE e SDS-PE/IITB costumam ter validade de 60 a 90 dias (verifique o prazo exato impresso em cada PDF).",
        "resumo_peculiaridades": [
            "EXIGÊNCIA DE RG DE PERNAMBUCO (SDS-PE / IITB): O sistema online de Antecedentes Criminais da SDS-PE / Instituto de Identificação Tavares Buril (IITB) emite automaticamente APENAS para portadores de RG expedido em Pernambuco (SDS/SSP-PE). Quem morou em PE com RG de outro estado precisa solicitar via Expresso Cidadão / Sede do IITB!",
            "PORTAL UNIFICADO DO TJPE (1º E 2º GRAUS): O novo portal 'certidoesunificadas.app.tjpe.jus.br' emite Cível e Criminal (1º e 2º graus, incluindo PJe e Justiça Militar Estadual), mas bloqueia emissão online quando há homônimo.",
            "MÚLTIPLOS TABELIONATOS DE PROTESTO NO RECIFE: Recife possui mais de um Tabelionato de Protesto; ao pedir via CENPROT, certifique-se de marcar todos os cartórios da comarca pelos últimos 5 anos.",
        ],
        "documentos": [
            {
                "id": "pe_tjpe_unificadas",
                "alinea": "Alíneas d, e, f, h",
                "titulo": "[PE] Certidões Negativas Cível e Criminal (1º e 2º Graus, Execução Penal e Justiça Militar Estadual) — TJPE",
                "orgao": "Tribunal de Justiça de Pernambuco (TJPE — Certidões Unificadas)",
                "canal": "ONLINE",
                "custo": "Gratuito",
                "validade_regra": "Geralmente 60 a 90 dias (conferir rodapé)",
                "url_primaria": "https://certidoesunificadas.app.tjpe.jus.br/",
                "label_url_primaria": "Certidões Unificadas TJPE (1º e 2º Graus)",
                "url_secundaria": "https://portal.tjpe.jus.br/",
                "label_url_secundaria": "Portal Institucional TJPE",
                "resumo": "Certidões judiciais estaduais de Pernambuco abrangendo sistemas físicos/legados e PJe (Cível, Criminal, Juizados e Justiça Militar Estadual).",
                "como_obter": (
                    "1) Acesse 'certidoesunificadas.app.tjpe.jus.br'.\n"
                    "2) Emita as certidões de Pessoa Física de 1º e 2º Graus para finalidade CÍVEL e para finalidade CRIMINAL (que já integra ações penais, execução penal/SEEU, juizados criminais e Justiça Militar Estadual).\n"
                    "3) ATENÇÃO — TUTELA E CURATELA EM PE: Ficam FORA do sistema de Certidões Unificadas do TJPE! Para obtê-la gratuitamente, solicite por e-mail ou Balcão Virtual à Diretoria do Foro da sua comarca (comarcas com 3 ou mais unidades judiciárias, ex.: diretoria.carpina@tjpe.jus.br) ou ao NRC (comarcas com até 2 unidades), podendo também complementar no 1º Ofício de Registro Civil (Livro E).\n"
                    "4) CASO DÊ HOMÔNIMO: O portal não gera o PDF na hora e orienta atendimento pelo Fórum da Comarca (em Recife: Fórum Des. Rodolfo Aureliano) ou e-mail 'antecedentes.tjpe@tjpe.jus.br'."
                ),
                "alerta": "Baixe tanto Cível quanto Criminal (verificando se contemplam 1º e 2º graus) e teste a abertura do PDF sem senha.",
            },
            {
                "id": "pe_sds_iitb_antecedentes",
                "alinea": "Alíneas g, j",
                "titulo": "[PE] Certidão de Antecedentes Criminais — SDS-PE / Instituto de Identificação Tavares Buril (IITB)",
                "orgao": "Secretaria de Defesa Social de Pernambuco (SDS-PE) / IITB (Polícia Científica / PCPE)",
                "canal": "ONLINE (RG-PE) / PRESENCIAL",
                "custo": "Gratuito",
                "validade_regra": "Validade impressa no documento (geralmente 90 dias)",
                "url_primaria": "http://www.servicos.sds.pe.gov.br/antecedentes/public/pages/certidaoAntecedentesCriminais/certidaoAntecedentesCriminaisEmitir.jsf",
                "label_url_primaria": "Emitir Antecedentes Online SDS-PE / IITB",
                "url_secundaria": "https://www.sds.pe.gov.br/",
                "label_url_secundaria": "Portal Oficial SDS-PE",
                "resumo": "Atestado oficial de antecedentes policiais estaduais emitido pelo Instituto de Identificação Tavares Buril (IITB/SDS-PE), atendendo às alíneas 'g' e 'j' em Pernambuco.",
                "como_obter": (
                    "• SE VOCÊ TEM RG EMITIDO EM PERNAMBUCO (SDS/SSP-PE): Acesse o link direto de serviços da SDS-PE, informe número do RG-PE, nome completo, filiação e data de nascimento e gere o PDF na hora.\n"
                    "• SE VOCÊ MOROU EM PERNAMBUCO MAS SEU RG É DE OUTRO ESTADO (RN, PB, CE, etc.) OU DEU PENDÊNCIA: Compareça a uma unidade do 'Expresso Cidadão' (Recife: RioMar, Boa Vista, Cordeiro; Olinda; Caruaru; Petrolina; Garanhuns) ou à sede do IITB (Rua da Aurora, Boa Vista, Recife/PE), ou contate a Unidade Técnica de Identificação Criminal pelo e-mail institucional 'utic.criminal@iitb.pe.gov.br' enviando cópia do RG, CPF e requerimento."
                ),
                "alerta": "O servidor da SDS-PE utiliza protocolo HTTP legado ('http://www.servicos.sds.pe.gov.br/...'); caso seu navegador exiba aviso de HTTPS, autorize o carregamento da página oficial `.pe.gov.br`.",
            },
            {
                "id": "pe_pmpe_corregedoria",
                "alinea": "Alínea g",
                "titulo": "[PE] Esfera Militar Estadual em Pernambuco — Justiça Militar (TJPE) e Corregedoria Geral SDS-PE",
                "orgao": "Vara da Justiça Militar Estadual (TJPE) / Corregedoria Geral da SDS-PE (PMPE)",
                "canal": "ONLINE (CIVIS) / PRESENCIAL (MILITARES)",
                "custo": "Gratuito",
                "validade_regra": "Emitir até 90 dias do envio",
                "url_primaria": "https://certidoesunificadas.app.tjpe.jus.br/",
                "label_url_primaria": "Certidão Criminal/Militar (TJPE)",
                "url_secundaria": "https://www.sds.pe.gov.br/",
                "label_url_secundaria": "Portal SDS-PE (Corregedoria / Serviços)",
                "resumo": "Comprovação militar estadual em Pernambuco para candidatos civis (via TJPE) e militares/policiais (via Corregedoria Geral da SDS-PE / PMPE).",
                "como_obter": (
                    "• CANDIDATOS CIVIS: A certidão criminal unificada do TJPE abrange a Vara da Justiça Militar Estadual de Pernambuco; some-a à certidão federal do STM e à Declaração da Alínea 'l'.\n"
                    "• MILITARES, EX-MILITARES OU POLICIAIS DE PERNAMBUCO (PMPE, CBMPE, PCPE, PPPE): Solicite adicionalmente a Certidão Negativa Correcional (SIGPAD) junto à Corregedoria Geral da SDS-PE (Av. Conde da Boa Vista, Recife/PE) e certidão funcional na DGP/PMPE."
                ),
                "alerta": "Militares ou ex-militares nunca devem omitir vínculo anterior na Ficha de Informações.",
            },
            {
                "id": "pe_protesto_interdicao_cartorios",
                "alinea": "Alínea d",
                "titulo": "[PE] Certidão Negativa de Protesto de Títulos (5 Anos) e Registro Civil (Interdição/Tutela)",
                "orgao": "Tabelionatos de Protesto de PE / CENPROT e 1º Registro Civil das Pessoas Naturais",
                "canal": "ONLINE OU CARTÓRIO",
                "custo": "Pago (Emolumentos de Cartório)",
                "validade_regra": "Abrangência de 5 anos • Emitir até 90 dias do envio",
                "url_primaria": "https://www.pesquisaprotesto.com.br/",
                "label_url_primaria": "Solicitar Certidão Digital (CENPROT)",
                "url_secundaria": "https://www.registrocivil.org.br/",
                "label_url_secundaria": "Portal Registro Civil Nacional",
                "resumo": "Certidão negativa de protesto de títulos (últimos 5 anos) cobrindo todos os cartórios de protesto de cada município pernambucano onde residiu.",
                "como_obter": (
                    "• PROTESTO DE TÍTULOS: Solicite a Certidão Negativa Digital (período de 5 anos) pela plataforma CENPROT ('pesquisaprotesto.com.br'), selecionando TODOS os Tabelionatos de Protesto da comarca onde morou (em Recife, Jaboatão, Olinda, Caruaru e Petrolina verifique se todos os ofícios de protesto do município foram incluídos no pedido).\n"
                    "• INTERDIÇÃO E TUTELA: Emita gratuitamente a certidão cível unificada no portal do TJPE; caso deseje complementar com certidão extrajudicial do Livro E, solicite no 1º Ofício de Registro Civil das Pessoas Naturais da comarca."
                ),
                "alerta": "Lembre-se de unir todas as certidões de protesto (caso haja mais de um cartório ou mais de uma cidade nos últimos 5 anos) em um único PDF organizado e sem senha.",
            },
        ],
    },
}
