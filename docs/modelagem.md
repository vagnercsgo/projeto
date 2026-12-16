Entidades: Unidades, Produtos, Estoque, Pedidos, Usuários, Item_Pedido, Pagamentos, Programa_Fidelidade

Relacionamentos:
Unidades 1 — N Estoque
Produtos 1 — N Estoque
Unidades 1 — N Pedidos
Usuários 1 — N Pedidos
Pedidos 1 — N Item_Pedido
Produtos 1 — N Item_Pedido
Pedidos 1 — N Pagamentos
Usuários 1 — N Programa_Fidelidade
Pedidos 1 — N Programa_Fidelidade


- Entidade Unidades
Id Unidade, número inteiro, obrigatório (Chave Primária)
Tipo, enumerador ('MATRIZ' ou 'FILIAL'), obrigatório
Ativa, verdadeiro/falso, obrigatório
Nome Unidade, texto, obrigatório
Endereço, texto, obrigatório
Cidade, texto, obrigatório
Estado, enumerador ('AC', 'AL', 'AP', 'AM', 'BA', 'CE', 'DF', 'ES', 'GO', 'MA', 'MT', 'MS', 'MG', 'PA', 'PB', 'PR', 'PE', 'PI', 'RJ', 'RN', 'RS', 'RO', 'RR', 'SC', 'SP', 'SE', 'TO'), obrigatório

- Entidade Produtos
Id Produto, número inteiro, obrigatório (Chave Primária)
Nome Produto, texto, obrigatório
Tipo, enumerador ('BEBIDA' ou 'COMIDA'), obrigatório (para o MVP, vou manter assim mesmo)
Descrição, texto, obrigatório
Ativo, verdadeiro/falso, obrigatório
Preço, número com 2 casas decimais, obrigatório (sempre maior que zero)

- Entidade Estoque
Id Unidade, número inteiro, obrigatório (Chave Estrangeira de Unidades)
Id Produto, número inteiro, obrigatório (Chave Estrangeira de Produtos)
Quantidade, número inteiro, obrigatório (maior ou igual a zero)
(Chave Composta entre Id Unidade e Id Produto)

- Entidade Usuários
Id Usuário, número inteiro, obrigatório (Chave Primária)
Nome Completo, texto, obrigatório
Tipo, enumerador ('ADMIN', 'OPERADOR', 'CLIENTE'), obrigatório
Ativo, verdadeiro/falso, obrigatório
Email, texto, obrigatório e único
Senha_Hash, texto, obrigatório
Consentimento Fidelidade, verdadeiro/falso, obrigatório
Saldo Programa Fidelidade, número inteiro, obrigatório (Inicia em zero, nunca negativo)

- Entidade Pedidos
Id Pedido, número inteiro, obrigatório (Chave Primária)
Id Unidade, número inteiro, obrigatório (Chave Estrangeira de Unidades)
Id Usuário, número inteiro, obrigatório (Chave Estrangeira de Usuários)
Data Hora, campo de data/hora, obrigatório
Canal Pedido, enumerador ('APP', 'TOTEM', 'BALCAO', 'PICKUP' e 'WEB'), obrigatório
Status, enumerador ('AGUARDANDO_PAGAMENTO', 'COZINHA', 'PRONTO', 'ENTREGUE' ou 'CANCELADO'), obrigatório
Valor Total, número com 2 casas decimais, obrigatório (sempre maior que zero)
Observações, texto, opcional

- Entidade Item_Pedido.
Id Pedido, número inteiro, obrigatório (Chave Estrangeira de Pedidos)
Id Produto, número inteiro, obrigatório (Chave Estrangeira de Produtos)
Quantidade, número inteiro, obrigatório (sempre maior que zero)
Preço unitário, número com 2 casas decimais, obrigatório (sempre maior que zero)
(Chave Composta entre Id Pedido e Id Produto)

- Entidade Pagamentos
Id Pagamento, número inteiro, obrigatório (Chave Primária)
Id Pedido, número inteiro, obrigatório (Chave Estrangeira de Pedidos)
Método, enumerador ('PIX', 'CARTAO_CREDITO', 'CARTAO_DEBITO', 'DINHEIRO'), obrigatório
Status, enumerador ('PENDENTE', 'APROVADO', 'RECUSADO', 'CANCELADO', 'ESTORNADO'), obrigatório
Valor, número com 2 casas decimais, obrigatório (sempre maior que zero)
Data Hora, campo de data/hora, obrigatório
Motivo Recusa, texto, opcional (utilizado apenas em caso de recusa de pagamento)

- Programa_Fidelidade
Id Programa Fidelidade, número inteiro, obrigatório (Chave Primária)
Id Usuário, número inteiro, obrigatório (Chave Estrangeira de Usuários)
Id Pedido, número inteiro, opcional (para atrelar o pedido que realizou o lançamento, se necessário) (Chave Estrangeira de Pedidos)
Tipo, enumerador ('CREDITO' ou 'DEBITO'), obrigatório (para dizer se é um resgate de pontos ou acúmulo)
Pontos, número inteiro, obrigatório (sempre maior que zero)
Data Hora, campo de data/hora, obrigatório
Descrição, texto, opcional