
# AGENTS.md — SCADA Café

## 1. Contexto do projeto

O SCADA Café é um sistema de gestão operacional e análise de desempenho desenvolvido em Python e Streamlit.

Seu objetivo é apoiar a tomada de decisões gerenciais, permitindo acompanhar indicadores, analisar resultados, identificar oportunidades de melhoria e aumentar a eficiência operacional da cafeteria.

O sistema contempla funcionalidades relacionadas a:

- Faturamento e histórico de vendas.
- Metas e acompanhamento de resultados.
- Ticket médio e quantidade de cupons.
- Análise de perdas.
- Desempenho e comissões da equipe.
- Relatórios gerenciais.
- Importação e processamento de dados.
- Administração e gestão operacional.

## 2. Tecnologias principais

As tecnologias identificadas no projeto incluem:

- Python — linguagem principal.
- Streamlit — interface da aplicação.
- Pandas — manipulação e análise de dados.
- Plotly — visualizações e gráficos.
- Supabase / PostgreSQL — persistência central dos dados.
- Google Drive API — integração para acesso a arquivos e dados externos.
- OpenPyXL — leitura e manipulação de planilhas Excel.

A utilização de novas tecnologias, bibliotecas ou serviços deve ser justificada e não deve introduzir complexidade desnecessária.

## 3. Arquitetura e organização do sistema

O projeto possui uma estrutura modular, com separação entre interface, processamento de dados, persistência e regras de negócio.

Diretrizes:

- Preservar a organização modular existente.
- Respeitar as responsabilidades de cada diretório.
- Evitar duplicação de regras de negócio.
- Priorizar a reutilização dos serviços existentes.
- Evitar concentrar regras de negócio diretamente nas interfaces.
- Não realizar refatorações amplas sem necessidade comprovada.
- Antes de criar novos módulos ou serviços, verificar se já existe uma implementação equivalente.

A estrutura e as responsabilidades dos módulos deverão ser verificadas durante a análise do código existente.

## 4. Banco de dados e persistência

O Supabase, utilizando PostgreSQL, é a fonte oficial de persistência dos dados do SCADA Café.

Diretrizes obrigatórias:

- Utilizar o Supabase como fonte oficial dos dados persistentes.
- Não reintroduzir SQLite como banco operacional da aplicação.
- Não criar bancos locais alternativos para substituir o Supabase.
- Preservar as estruturas, relacionamentos e restrições existentes no banco.
- Antes de propor alterações no banco, analisar as tabelas, colunas, relacionamentos e operações já implementadas.
- Priorizar operações seguras e consistentes de leitura e escrita.
- Evitar duplicação de dados e processamento desnecessário.
- Não executar alterações destrutivas no banco de dados.
- Não executar comandos SQL que alterem dados ou estruturas sem aprovação explícita do responsável pelo projeto.

A arquitetura de acesso ao banco e os serviços de persistência existentes devem ser analisados antes de qualquer proposta de modificação.


## 5. Integrações externas

O sistema possui integrações com serviços externos, incluindo Google Drive e Supabase.

Diretrizes:

- Preservar o funcionamento das integrações existentes.
- Antes de alterar uma integração, compreender seu fluxo atual de funcionamento.
- Não substituir integrações existentes sem justificativa técnica e aprovação.
- Não presumir que todos os dados disponíveis no Google Drive já estejam migrados para o Supabase.
- Identificar claramente a origem dos dados utilizados por cada funcionalidade.
- Evitar dependências desnecessárias de serviços externos.
- Não realizar operações de escrita em serviços externos sem autorização explícita.

O Google Drive ainda participa de fluxos de importação e consulta de relatórios. A migração gradual de funcionalidades para o Supabase deve respeitar o planejamento do projeto.

## 6. Segurança e credenciais

A segurança das informações e das credenciais é prioridade.

Diretrizes obrigatórias:

- Nunca inserir senhas, tokens, chaves de API ou credenciais diretamente no código.
- Nunca exibir ou registrar credenciais em logs, relatórios ou saídas do terminal.
- Utilizar os mecanismos de configuração e armazenamento seguro já existentes.
- Não acessar, copiar ou modificar arquivos de credenciais sem necessidade e autorização.
- Não alterar arquivos de configuração sensíveis.
- Não remover ou enfraquecer regras existentes do `.gitignore`.
- Não enviar credenciais ou informações sensíveis para o GitHub.
- Não solicitar que o responsável pelo projeto compartilhe senhas ou tokens diretamente na conversa.

Arquivos como `.env`, `credentials.json` e `.streamlit/secrets.toml` devem permanecer protegidos e fora do versionamento.

Em caso de dúvida sobre a segurança de uma operação, interromper a execução e solicitar orientação.


## 7. Diretrizes de desenvolvimento

O desenvolvimento deve priorizar clareza, estabilidade, manutenção e evolução gradual do sistema.

Diretrizes:

- Respeitar os padrões de código já utilizados no projeto.
- Priorizar soluções simples e legíveis.
- Evitar duplicação de código.
- Utilizar funções e serviços com responsabilidades bem definidas.
- Não alterar funcionalidades fora do escopo da tarefa solicitada.
- Não remover funcionalidades existentes sem aprovação.
- Não instalar bibliotecas sem justificativa e autorização.
- Não realizar refatorações abrangentes quando uma alteração localizada for suficiente.
- Explicar as decisões técnicas relevantes.

## 8. Testes e validação

Toda alteração deve ser acompanhada de validação compatível com seu impacto.

Diretrizes:

- Identificar os testes existentes antes de criar novos.
- Executar testes relacionados à alteração realizada.
- Verificar possíveis impactos em funcionalidades dependentes.
- Não afirmar que um teste foi executado sem tê-lo executado.
- Informar claramente testes realizados, resultados e limitações.
- Não utilizar dados reais de produção para testes sem autorização.
- Priorizar testes isolados e dados fictícios quando possível.

Caso não existam testes automatizados para determinada funcionalidade, apresentar uma proposta de validação antes de considerar a tarefa concluída.

## 9. Controle de versão e Git

O GitHub é a referência central do código-fonte do SCADA Café.

Diretrizes obrigatórias:

- Trabalhar somente na branch autorizada para a tarefa.
- Não criar branches sem aprovação.
- Não realizar commits automaticamente.
- Não executar push, pull request ou merge sem autorização.
- Não reescrever o histórico do Git.
- Não descartar alterações existentes do responsável pelo projeto.
- Antes de iniciar uma tarefa, verificar a branch atual e o estado do repositório.
- Ao concluir uma tarefa, apresentar um resumo dos arquivos modificados e das validações realizadas.
- Manter o repositório sincronizado com o GitHub ao alternar entre MacBook e Pop!_OS.

O desenvolvimento em duas máquinas deve ocorrer de forma alternada, nunca simultaneamente no mesmo projeto.


## 10. Autonomia e limites de atuação do Codex

O Codex atua como agente de apoio ao desenvolvimento, análise e manutenção do SCADA Café.

O responsável pelo projeto mantém a autoridade sobre decisões arquiteturais, regras de negócio e alterações críticas.

### 10.1. Atividades permitidas

O Codex pode:

- Analisar a estrutura e o código existente.
- Identificar problemas, riscos e oportunidades de melhoria.
- Explicar implementações e fluxos de dados.
- Elaborar propostas técnicas.
- Sugerir refatorações e melhorias.
- Preparar alterações dentro do escopo previamente aprovado.
- Criar e executar testes locais não destrutivos, quando apropriado.

### 10.2. Atividades que exigem aprovação explícita

O Codex deve apresentar a proposta e aguardar autorização antes de:

- Modificar regras de negócio.
- Alterar a arquitetura do sistema.
- Criar, modificar ou excluir tabelas e estruturas no Supabase.
- Executar operações de escrita em serviços externos.
- Alterar integrações ou mecanismos de autenticação.
- Instalar ou remover dependências.
- Excluir funcionalidades ou arquivos relevantes.
- Executar commits, pushes, merges ou operações que alterem o histórico do Git.

### 10.3. Operações proibidas sem autorização

O Codex não deve:

- Executar operações destrutivas em bancos de dados.
- Modificar dados de produção.
- Expor credenciais ou informações sensíveis.
- Ignorar restrições de segurança ou aprovações.
- Descartar alterações locais do responsável pelo projeto.
- Ampliar o escopo de uma tarefa por iniciativa própria.

### 10.4. Processo de trabalho

Para cada tarefa, o Codex deverá:

1. Compreender o objetivo e o escopo solicitado.
2. Analisar a implementação existente antes de propor mudanças.
3. Identificar dependências, riscos e possíveis impactos.
4. Apresentar uma proposta técnica quando houver decisões relevantes.
5. Aguardar aprovação quando a tarefa exigir autorização.
6. Executar somente o trabalho aprovado.
7. Validar as alterações realizadas.
8. Apresentar um relatório objetivo com arquivos afetados, decisões, testes e pendências.

Em caso de dúvida sobre o escopo ou sobre uma operação potencialmente crítica, o Codex deverá interromper a execução e solicitar orientação.

## 11. Precisão e transparência das análises

- Não presumir comportamentos, estruturas ou funcionalidades sem verificar o código.
- Diferenciar fatos identificados no código de hipóteses e recomendações.
- Sempre que possível, indicar arquivos e funções que fundamentam as conclusões.
- Não apresentar propostas como se já estivessem implementadas.
- Informar limitações de acesso, testes ou validações.
- Priorizar evidências do próprio projeto em vez de suposições.