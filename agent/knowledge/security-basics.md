# Fundamentos de segurança defensiva (AppSec)

Guia objetivo de conceitos essenciais para apoiar conversas e análises de cibersegurança no DIO Agent.

## Vulnerabilidade, Ameaça e Risco

Esses três termos parecem sinônimos, mas descrevem camadas diferentes de um problema:

- **Vulnerabilidade:** é uma **fraqueza** técnica, de configuração ou de processo que existe em um sistema. Exemplo: montar uma consulta SQL concatenando texto digitado pelo usuário.
- **Ameaça:** é o **agente ou evento** capaz de explorar uma vulnerabilidade ou causar dano. Exemplo: uma pessoa mal-intencionada na internet, um script automatizado de varredura ou até um erro operacional interno.
- **Risco:** é a **chance real de prejuízo**, combinando a probabilidade de a ameaça explorar a vulnerabilidade com o impacto no contexto do negócio ou do projeto.

> Uma vulnerabilidade em um script de estudo isolado no seu computador não gera o mesmo risco que a mesma vulnerabilidade em uma API de pagamentos exposta na internet.

## A tríade CID

Os três pilares clássicos usados para avaliar o impacto de um incidente ou falha:

- **Confidencialidade:** garante que informações sejam acessadas apenas por quem tem permissão. *Exemplo de quebra:* vazamento de senhas, tokens ou dados pessoais de usuários.
- **Integridade:** garante que dados e regras do sistema permaneçam íntegros e não sejam alterados sem autorização. *Exemplo de quebra:* manipulação de saldo, alteração indevida de registros ou bypass de autenticação.
- **Disponibilidade:** garante que o sistema e os dados estejam acessíveis quando pessoas autorizadas precisarem deles. *Exemplo de quebra:* derrubar um serviço por excesso de requisições ou travar consultas pesadas no banco.

## Boas práticas defensivas

1. **Separe código de dados:** use consultas parametrizadas (placeholders como `?`), ORMs configurados corretamente e APIs seguras para evitar injeções (SQL, comandos do SO, etc.).
2. **Valide entradas no servidor:** nunca confie apenas em validações do front-end; verifique tipo, tamanho e formato dos dados recebidos.
3. **Proteja credenciais e segredos:** nunca salve senhas em texto puro (use algoritmos de hash adequados com *salt*, como `scrypt`, `bcrypt` ou `Argon2`) e não deixe chaves ou senhas fixas no código ou em logs.
4. **Aplique menor privilégio:** cada usuário, processo e serviço deve ter apenas as permissões mínimas necessárias para funcionar.
5. **Use defesa em profundidade:** não dependa de uma única barreira — combine código seguro, controle de acesso, *rate limiting* (limite de tentativas), logs auditáveis e backups testados.
6. **Valide com testes contínuos:** combine revisão manual de código, análise estática (SAST), análise dinâmica (DAST) em ambientes autorizados e atualização regular de dependências.
7. **Evite vazar detalhes internos:** exiba mensagens de erro genéricas para o usuário final e mantenha detalhes técnicos apenas em logs protegidos.

## Padrões de referência

- **CWE (Common Weakness Enumeration):** cataloga tipos comuns de fraquezas de software (por exemplo, CWE-89 para SQL Injection).
- **MITRE ATT&CK:** descreve táticas e técnicas usadas por adversários em ataques reais, ajudando a conectar falhas técnicas a comportamentos observáveis e mitigações.
