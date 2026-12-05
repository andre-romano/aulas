
# Estudo Dirigido 8 – Avaliação de Confiança e Proteção

**Objetivo Geral:**
Capacitar os alunos a aplicar práticas de **garantia de proteção, segurança e confiança** no ciclo de vida de software, com foco em análise estática automatizada, inspeção em pares, testes de segurança, casos de confiança e construção de argumentos estruturados de segurança.

## Código com Falhas de Segurança e Confiabilidade

```python
class Banco:
    def __init__(self):
        self.saldo = 1000

    def sacar(self, valor):
        assert valor >= 0
        if valor <= self.saldo:
            self.saldo -= valor
            print(f"Saque de R${valor} realizado com sucesso.")
        else:
            print("Saldo insuficiente.")

    def depositar(self, valor):
        self.saldo += valor

    def transferir(self, destino, valor):
        if valor <= self.saldo:
            self.saldo -= valor
            destino.saldo += valor
            print("Transferência realizada.")
        else:
            print("Saldo insuficiente.")
```

## Atividade

### Etapa 1 – Análise Estática Automatizada (30 min)

**Ferramentas sugeridas:** `pylint`, `bandit`, `mypy`, `pyflakes`

1. Rode pelo menos 2 ferramentas estáticas, dentre as descritas acima, no código.
2. Anote alertas e erros identificados.
3. Classifique os problemas segundo:
   - Erros sintáticos
   - Problemas de boas práticas
   - Falhas de proteção
   - Vulnerabilidades potenciais

**Resultado esperado:** Tabela de achados da análise estática.

### Etapa 2 – Inspeção com Programação em Par (30 min)

**Atividade:** EM DUPLA

1. Execute **pair programming reverso**: um aluno lê o código linha por linha, outro valida regras de proteção e confiança.
2. Verifique se há:
   - Ausência de verificação de tipos
   - Uso inseguro de `assert`
   - Falta de encapsulamento do estado (`saldo` é acessível diretamente)

**Resultado esperado:** Relatório simples com observações e sugestões de refatoração.

### Etapa 3 – Testes de Proteção Automatizados com Ferramentas (40 min)

**Ferramentas sugeridas:** `bandit`, `pytest`, `hypothesis`

1. Escreva casos de teste para operações de saque, depósito e transferência.
2. Execute testes exploratórios, levantando hipoteses de erros prováveis e para inputs inesperados.
3. Rode o `bandit` para detectar falhas comuns de segurança (ex.: uso de `assert` em produção).

**Resultado esperado:** Log dos testes e discussão sobre coberturas e falhas.

### Etapa 4 – Casos de Confiança e Requisitos Derivados (30 min)

1. Elabore **3 casos de confiança**
2. Derive os **requisitos funcionais e não funcionais** de segurança/confiabilidade para cada caso.

**Exemplo:**

| Caso de Confiança                          | Requisito Derivado                                |
| ------------------------------------------ | ------------------------------------------------- |
| Saque com valor negativo não reduz o saldo | O sistema deve bloquear saques com valor inválido |

### Etapa 5 – Argumentos Estruturados e Hierarquia de Afirmações (45 min)

1. Crie argumentos hierárquicos baseada no modelo GSN (*Goal Structured Notation*), que demanda que cada argumento seja sustentado por evidências e estratégias, contendo:
   - Objetivo (ex: Garantir integridade do saldo)
   - Subobjetivos (ex: Validar entradas, evitar acesso direto ao estado)
   - Estratégias (ex: Uso de análise estática, encapsulamento)
   - Evidências (ex: Logs de `bandit`, `pytest`, revisão em pares)

**Resultado esperado:** Árvore de afirmações estruturadas (diagrama em papel, slides ou em ferramentas de desenho como draw.io, Canva ou similares).

### Etapa 6 – Reflexão e Aplicação Crítica (30 min)

**Discuta em grupo:**

1. O que faltava no código original que comprometia a confiança?
2. A análise estática foi suficiente? O que só foi visto na inspeção?
3. Como transformar os resultados em melhorias estruturais no sistema?

Apresente seus resultados em sala, destacando os pontos críticos de confiança e proteção, e proponha um plano de ação para mitigação das falhas encontradas.
