
# Exercícios - Comunicação e Modos de Transmissão

**Sumário**:
- [Exercícios - Comunicação e Modos de Transmissão](#exercícios---comunicação-e-modos-de-transmissão)
  - [Caderno de Questões](#caderno-de-questões)
  - [Gabarito](#gabarito)

## Caderno de Questões

**Instrução:** Assinale uma única alternativa em cada questão.

---

**Questão 01**
Um host na rede `192.168.10.0/24` transmite um pacote endereçado a `192.168.10.255`, interligada por switches a um roteador conectado a outras redes. Nesse cenário, o quadro de broadcast:

a) é replicado pelo roteador para todas as redes vizinhas a fim de localizar o destinatário final.

b) é encaminhado pelos switches para todas as portas, exceto a de entrada, ficando restrito à rede local.

c) é entregue apenas aos dispositivos inscritos previamente em um grupo multicast na mesma sub-rede.

d) retorna exclusivamente pela porta de entrada do switch para confirmar o recebimento ao emissor.

e) Nenhuma das alternativas anteriores

---

**Questão 02**
Em uma rede local com quatro computadores conectados a um switch recém-inicializado, o `PC1` executa o primeiro comando `ping` para o `PC2`. Considerando a sequência observada no modo de simulação descrito no material, ocorre que:

a) tanto a solicitação ARP quanto o pacote ICMP são enviados em unicast, pois o switch conhece previamente todas as portas.

b) o pacote ICMP é transmitido primeiro em broadcast para mapear a rota, seguido de uma resposta ARP em multicast.

c) ambos os pacotes são replicados em broadcast para todas as portas, gerando uma tempestade de broadcast na rede.

d) o pacote ARP é enviado em broadcast para descobrir o MAC do `PC2` e, após o aprendizado do switch, o ICMP segue em unicast.

e) Nenhuma das alternativas anteriores

---

**Questão 03**
Em uma rede local com grande número de dispositivos enviando solicitações de descoberta simultaneamente, observa-se uma tempestade de broadcast (*broadcast storm*). Esse fenômeno se caracteriza pelo fato de que:

a) os dispositivos ficam ocupados processando broadcasts excessivos, impedindo a comunicação normal na rede.

b) o roteador bloqueia permanentemente o tráfego unicast para priorizar a replicação seletiva de grupos multicast.

c) os switches descartam todos os quadros ARP recebidos antes de encaminhá-los às demais portas conectadas.

d) o endereço IP de broadcast passa a funcionar como comunicação ponto a ponto entre dois hosts específicos.

e) Nenhuma das alternativas anteriores

---

**Questão 04**
Uma universidade transmite uma aula ao vivo para um grupo específico de computadores em sua infraestrutura, evitando sobrecarregar máquinas não interessadas ou gerar múltiplos fluxos individuais idênticos. Sobre a modalidade adequada a esse cenário, assinale a alternativa correta.

a) O unicast é a melhor escolha, pois replica um único pacote nos switches para alcançar todos os alunos simultaneamente.

b) O broadcast deve ser empregado, visto que entrega o fluxo exclusivamente aos hosts inscritos no grupo de interesse.

c) No multicast, o emissor precisa transmitir uma cópia separada do fluxo para cada destinatário antes de atingir o roteador.

d) O multicast restringe-se estritamente ao transporte de dados de navegação web e acesso remoto via SSH.

e) Nenhuma das alternativas anteriores

---

**Questão 05**
Ao comparar as modalidades fundamentais de comunicação em redes de computadores quanto à replicação e ao escopo de entrega, verifica-se que:

a) no unicast, a replicação ocorre de forma distribuída por todo o domínio de broadcast para garantir a entrega 1-1.

b) o broadcast e o multicast possuem o mesmo escopo de entrega, diferindo apenas pelo uso exclusivo de cabos ópticos no segundo.

c) no multicast, o mesmo pacote é replicado pelos equipamentos de rede conforme o grupo, atingindo apenas os interessados.

d) protocolos como SSH e transferência de arquivos para um servidor são aplicações típicas da modalidade broadcast.

e) Nenhuma das alternativas anteriores

---

**Questão 06**
Quando um computador sem endereço IP configurado é conectado a uma rede local, ele inicia o processo de obtenção automática de endereço utilizando o protocolo DHCP. Considerando as características das formas de comunicação descritas no material, esse comportamento justifica-se porque:

a) o dispositivo envia uma solicitação unicast diretamente ao roteador utilizando o endereço IP de broadcast de outra sub-rede.

b) solicitações DHCP iniciais utilizam broadcast na rede local para alcançar todos os dispositivos do domínio sem exigir IP prévio.

c) o pacote inicial é encaminhado pelo roteador em broadcast para redes externas até localizar um servidor de arquivos.

d) o protocolo ARP impede o envio de pacotes em broadcast enquanto o computador não possuir um servidor SSH ativo.

e) Nenhuma das alternativas anteriores

---

**Questão 07**
Sobre os modos de transmissão que regem a direção e a simultaneidade do fluxo de dados em enlaces de comunicação, assinale a afirmação correta.

a) No modo simplex, a comunicação é bidirecional e alternada, permitindo que ambos os dispositivos transmitam em momentos distintos.

b) Em enlaces half-duplex, um dispositivo transmite e recebe simultaneamente na mesma frequência sem risco de interferência.

c) Transmissões de rádio e televisão comercial operam em modo full-duplex, enquanto chamadas telefônicas operam em modo simplex.

d) No modo full-duplex, os dispositivos transmitem e recebem dados simultaneamente, como ocorre nas redes Ethernet modernas.

e) Nenhuma das alternativas anteriores

---

**Questão 08**
Em uma rede sem fio, um ponto de acesso Wi-Fi comunica-se com um notebook por meio de um único canal de radiofrequência. Caso ambos transmitam dados exatamente no mesmo instante nesse canal, a comunicação falha porque:

a) o canal Wi-Fi opera em modo half-duplex e a transmissão simultânea gera sobreposição de sinais e interferência destrutiva.

b) o modo simplex do ponto de acesso impede que o notebook envie quadros de resposta em qualquer intervalo de tempo.

c) o ponto de acesso utiliza comunicação full-duplex na mesma frequência, convertendo os sinais simultâneos em quadros unicast.

d) a interferência entre ondas de rádio aumenta a largura de banda nominal do canal, tornando o pacote ilegível ao receptor.

e) Nenhuma das alternativas anteriores

---

**Questão 09**
Em uma simulação no Packet Tracer, os computadores `PC3` e `PC4`, conectados a um mesmo hub, iniciam transmissões simultâneas um para o outro. Com base no modo de transmissão do hub descrito no material, observa-se que:

a) o hub armazena um dos quadros em buffer interno e entrega ambos em sequência devido à sua operação full-duplex.

b) apenas o pacote do `PC3` chega ao destino, enquanto o quadro do `PC4` é redirecionado em multicast para os demais hosts.

c) não ocorre colisão porque o hub separa cada porta em um canal de frequência independente para envio e recepção simultâneos.

d) os sinais elétricos somam suas capacidades de transmissão, dobrando a vazão efetiva entre os dois computadores.

e) Nenhuma das alternativas anteriores

---

**Questão 10**
Um enlace Ethernet possui capacidade nominal de $100\text{ Mbps}$ em cada sentido. Comparando a operação desse enlace em modo *half-duplex* e em modo *full-duplex* para a transferência unilateral de um arquivo de $1\text{ MB}$, conclui-se corretamente que:

a) em *full-duplex*, o tempo de envio do arquivo cai pela metade porque a capacidade unidirecional passa a ser de $200\text{ Mbps}$.

b) em *half-duplex*, o enlace permite transmitir $100\text{ Mbps}$ e receber $100\text{ Mbps}$ ao mesmo tempo sem compartilhamento de canal.

c) o tempo para enviar o arquivo será o mesmo em ambos os modos, pois a capacidade de transmissão no sentido de envio é de $100\text{ Mbps}$.

d) o modo *full-duplex* reduz a largura de banda de cada sentido para $50\text{ Mbps}$ para evitar disputa pelo meio físico.

e) Nenhuma das alternativas anteriores

---

**Questão 11**
Um enlace de rede possui largura de banda nominal de $200\text{ Mbps}$. Desconsiderando perdas, cabeçalhos e limitações de equipamentos, a taxa máxima teórica de transferência de arquivos em megabytes por segundo ($\text{MB/s}$) nesse enlace é de:

a) $25\text{ MB/s}$, pois cada byte equivale a $8\text{ bits}$ e a largura de banda é expressa em bits por segundo.

b) $200\text{ MB/s}$, visto que megabits por segundo e megabytes por segundo representam a mesma unidade de medida.

c) $1.600\text{ MB/s}$, obtida multiplicando-se a largura de banda nominal por $8\text{ bits}$ por byte.

d) $12,5\text{ MB/s}$, valor fixo máximo para qualquer conexão Ethernet operando em modo *full-duplex*.

e) Nenhuma das alternativas anteriores

---

**Questão 12**
Durante o download de um arquivo em uma conexão com capacidade nominal de $100\text{ Mbps}$, ferramentas de monitoramento registram uma vazão efetiva total de $80\text{ Mbps}$, dos quais apenas $68\text{ Mbps}$ correspondem aos dados úteis entregues à aplicação. Esses três valores representam, respectivamente:

a) *throughput*, *goodput* e largura de banda.

b) largura de banda, *goodput* e *throughput*.

c) *goodput*, largura de banda e *throughput*.

d) largura de banda, *throughput* e *goodput*.

e) Nenhuma das alternativas anteriores

---

**Questão 13**
Um usuário realiza a transferência completa de um arquivo de $150\text{ MB}$ para um servidor remoto em exatamente $24\text{ segundos}$. Aplicando a relação entre tamanho de arquivo e vazão efetiva apresentada no material, o *throughput* aproximado dessa transferência foi de:

a) $6,25\text{ Mbps}$

b) $50\text{ Mbps}$

c) $18,75\text{ Mbps}$

d) $400\text{ Mbps}$

e) Nenhuma das alternativas anteriores

---

**Questão 14**
Uma empresa contrata um enlace dedicado com largura de banda nominal de $500\text{ Mbps}$, mas observa que o *throughput* alcançado nas transferências de arquivos nunca atinge esse valor máximo. De acordo com o material, essa diferença ocorre porque:

a) o *throughput* mede exclusivamente o tempo de ida e volta dos pacotes em milissegundos, ignorando o volume de dados.

b) a largura de banda desconsidera os bits de controle, enquanto o *throughput* contabiliza apenas o atraso entre saltos de roteadores.

c) o *goodput* supera a largura de banda nominal sempre que o protocolo de transporte realiza retransmissões de pacotes.

d) conexões com alta largura de banda operam obrigatoriamente em modo *simplex*, reduzindo a capacidade efetiva à metade.

e) Nenhuma das alternativas anteriores

---

**Questão 15**
Um usuário dispõe de uma conexão de $500\text{ Mbps}$ com tempo de ida e volta (RTT) de $120\text{ ms}$ até o servidor, enquanto outro possui $100\text{ Mbps}$ com RTT de $15\text{ ms}$. Considerando a relação entre largura de banda, latência e tipo de aplicação descrita no material, conclui-se que:

a) a primeira conexão oferece melhor experiência em jogos online porque a largura de banda de $500\text{ Mbps}$ compensa o RTT de $120\text{ ms}$.

b) o RTT de $15\text{ ms}$ corresponde apenas à latência unidirecional de ida, devendo ser dobrado para representar o retorno do pacote.

c) a primeira conexão permite baixar arquivos grandes rapidamente, mas prejudica interações em tempo real devido à latência elevada.

d) a redução do número de roteadores intermediários no caminho tende a aumentar a fila de processamento e elevar a latência.

e) Nenhuma das alternativas anteriores

---

**Questão 16**
Durante uma transmissão de áudio e vídeo por *streaming*, os pacotes chegam ao receptor com tempos de resposta irregulares (ex.: $20\text{ ms}$, $21\text{ ms}$, $85\text{ ms}$ e $22\text{ ms}$). Para evitar interrupções na reprodução causadas por essa variação, a aplicação utiliza um mecanismo conhecido como:

a) *buffer*, que armazena temporariamente os pacotes recebidos para manter a reprodução regular do fluxo.

b) tempestade de broadcast, que replica os pacotes atrasados para todas as portas do switch local.

c) modo *simplex*, que bloqueia o envio de confirmações de recebimento para estabilizar a latência unidirecional.

d) *goodput*, que descarta os cabeçalhos dos pacotes atrasados para converter o atraso em largura de banda extra.

e) Nenhuma das alternativas anteriores

---

**Questão 17**
Ao analisar dois enlaces de rede distintos, um técnico constata que o Enlace X mantém tempos de resposta constantes em torno de $110\text{ ms}$, enquanto o Enlace Y oscila frequentemente entre $12\text{ ms}$ e $95\text{ ms}$. Com base na distinção entre latência e *jitter* apresentada no material, é correto afirmar que:

a) o Enlace X apresenta *jitter* elevado por possuir latência superior a $100\text{ ms}$, enquanto o Enlace Y possui *jitter* nulo.

b) ambos os enlaces apresentam o mesmo nível de *jitter*, pois a métrica depende exclusivamente da largura de banda contratada.

c) o Enlace Y é ideal para chamadas VoIP sem necessidade de *buffer*, já que sua latência mínima atinge $12\text{ ms}$.

d) o Enlace X possui latência elevada com baixo *jitter* (estável), enquanto o Enlace Y possui instabilidade (alto *jitter*).

e) Nenhuma das alternativas anteriores

---

**Questão 18**
Em um teste de diagnóstico de rede, uma estação transmitiu $4.000\text{ pacotes}$ para um servidor, dos quais $3.860$ foram recebidos com sucesso no destino. De acordo com a fórmula apresentada no material, a taxa de perda de pacotes (*packet loss*) observada foi de:

a) $0,35\%$

b) $3,5\%$

c) $96,5\%$

d) $14,0\%$

e) Nenhuma das alternativas anteriores

---

**Questão 19**
Quando ocorre perda de pacotes durante uma comunicação na Internet, o comportamento da recuperação dos dados varia conforme o protocolo de transporte utilizado. De acordo com o material, sobre a atuação do TCP e do UDP diante de perdas, assinale a alternativa correta.

a) O UDP realiza retransmissões automáticas nativas a cada pacote perdido, enquanto o TCP descarta definitivamente os dados incompletos.

b) Tanto o TCP quanto o UDP dependem exclusivamente de *jitter buffers* nos roteadores para retransmitir pacotes corrompidos por colisão.

c) No TCP, a retransmissão de pacotes perdidos elimina o congestionamento do enlace e eleva o *throughput* acima da largura de banda.

d) No UDP, cabe ao próprio protocolo de transporte detectar a falha e reenviar o pacote sem qualquer interferência do aplicativo.

e) Nenhuma das alternativas anteriores

---

**Questão 20**
Um usuário relata lentidão acentuada ao carregar páginas web, embora os testes indiquem uma latência baixa e estável de $20\text{ ms}$ até o servidor. Considerando as métricas relevantes para navegação web e o diagnóstico de ferramentas de rede descritos no material, conclui-se que:

a) o problema decorre exclusivamente da latência unidirecional de $20\text{ ms}$, pois valores acima de $10\text{ ms}$ inviabilizam o tráfego web.

b) a existência de um salto sem resposta no comando `traceroute` comprova necessariamente falha física de roteamento e perda total de pacotes.

c) devem ser investigados o *throughput* e a perda de pacotes, pois a baixa latência isolada não garante boa vazão efetiva na entrega dos dados.

d) a substituição do protocolo TCP pelo UDP eliminará a demora ao forçar a retransmissão automática dos dados perdidos no enlace.

e) Nenhuma das alternativas anteriores

---

## Gabarito

Veja o arquivo [3_gabarito](./3_gabarito.md) para conferir as respostas dos exercícios acima.