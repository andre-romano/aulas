
# Exercícios - Endereçamento IP e Sub-redes

**Sumário**:
- [Exercícios - Endereçamento IP e Sub-redes](#exercícios---endereçamento-ip-e-sub-redes)
  - [Caderno de Questões](#caderno-de-questões)
  - [Gabarito](#gabarito)

## Caderno de Questões

**Instrução:** Assinale uma única alternativa em cada questão.

--- 

**Questão 01.**
Um notebook desconecta-se da rede local A (`192.168.1.0/24`) e conecta-se à rede local B (`10.0.0.0/8`). Sobre a identificação de sua placa de rede nesse cenário, assinale a afirmação correta.

a) O endereço MAC é alterado para pertencer à faixa `10.0.0.0/8`, enquanto o endereço IP permanece fixo.

b) Tanto o endereço MAC quanto o endereço IP são redefinidos pelo fabricante da placa para refletir a nova rede.

c) O notebook mantém o mesmo endereço MAC da placa de rede, mas recebe um novo endereço IP válido na rede B.

d) A comunicação com outros dispositivos dentro da rede B exigirá um roteador para traduzir o endereço MAC local.

e) Nenhuma das alternativas anteriores

---

**Questão 02.**
Ao analisar a documentação de um roteador, um técnico identifica as interfaces `gig0/1` e `fa1/3`. Com base na nomenclatura e nas capacidades dessas interfaces, conclui-se que:

a) `gig0/1` opera a 1 Gbps na porta 1 da placa GigabitEthernet0, enquanto `fa1/3` opera a 100 Mbps.

b) `gig0/1` opera a 100 Mbps na porta 0 da placa 1, enquanto `fa1/3` opera a 1 Gbps na porta 3.

c) ambas as interfaces compartilham o mesmo endereço IP por pertencerem ao mesmo equipamento de camada 3.

d) `fa1/3` é uma interface de camada 2 exclusiva de switches, incapaz de receber um endereço IP.
e) Nenhuma das alternativas anteriores

---

**Questão 03.**
Em uma topologia com duas sub-redes distintas interligadas por um roteador, o `PC0` da sub-rede A não consegue enviar pacotes ao `PC3` da sub-rede B, embora consiga comunicar-se com o switch local. Considerando a configuração exigida para redes IP, qual diagnóstico explica corretamente a falha?

a) O switch da sub-rede A não possui um endereço IP configurado em suas portas de acesso para rotear os pacotes até a sub-rede B.

b) O endereço MAC do `PC0` pertence à faixa da sub-rede A e precisa ser convertido pelo switch antes de alcançar o roteador.

c) O gateway padrão configurado no `PC0` foi definido com o endereço de broadcast da sub-rede B, bloqueando o retorno.

d) As interfaces do roteador conectadas às sub-redes A e B foram configuradas com endereços IP diferentes entre si.

e) Nenhuma das alternativas anteriores

---

**Questão 04.**
Durante o encaminhamento de dados entre duas redes locais distintas conectadas a um mesmo roteador, ocorre a manipulação de unidades de dados das camadas 2 e 3 do modelo OSI. Sobre esse processo, é correto afirmar que:

a) switches encaminham pacotes na camada 3 baseando-se nos octetos iniciais do endereço IP de destino.

b) roteadores encaminham pacotes na camada 3 utilizando endereços IP para selecionar a interface de saída correta.

c) hubs e switches utilizam endereços IP distintos em cada porta física para segmentar redes de camada 3.

d) o protocolo IP atua na camada 2 do modelo OSI para entregar quadros diretamente entre interfaces no mesmo enlace.

e) Nenhuma das alternativas anteriores

---

**Questão 05.**
Um dispositivo recebeu o endereço IPv4 `192.168.26.34`. Aplicando as regras de conversão para octetos de 8 bits apresentadas no material, os valores binários correspondentes ao terceiro e ao quarto octetos são, respectivamente:

a) `11010000` e `10001000`

b) `00011010` e `00100100`

c) `00011100` e `00100010`

d) `00011010` e `00100010`

e) Nenhuma das alternativas anteriores

---

**Questão 06.**
O esgotamento dos endereços IPv4 motivou o desenvolvimento do IPv6. Considerando a estrutura binária e a capacidade total de endereçamento de ambos os protocolos, assinale a alternativa correta.

a) O IPv4 possui 32 bits ($2^{32}$ endereços), enquanto o IPv6 utiliza 128 bits ($2^{128}$ endereços) e mantém os fundamentos gerais do endereçamento.

b) O IPv4 divide-se em 4 octetos de 32 bits cada, totalizando $2^{128}$ endereços insuficientes para a população mundial.

c) O IPv6 utiliza endereços de 64 bits divididos em 8 octetos, oferecendo exatamente o dobro de endereços do IPv4.

d) Cada octeto de um endereço IPv4 permite representar 255 valores distintos, variando de 1 a 255.

e) Nenhuma das alternativas anteriores

---

**Questão 07.**
Um administrador avalia o uso dos prefixos `/31` e `/32` para atribuir endereços IP a estações de trabalho em uma rede local. De acordo com a formulação matemática de endereços utilizáveis apresentada no material, conclui-se que:

a) o prefixo `/31` fornece 2 endereços utilizáveis para hosts e o `/32` fornece 1 endereço utilizável.

b) o prefixo `/31` possui 2 bits de host e o `/32` possui 1 bit de host, ambos inviáveis por falta de broadcast.

c) ambos são especiais e não podem endereçar hosts, resultando em $0$ e $-1$ IPs utilizáveis, respectivamente.

d) apenas o prefixo `/32` é inviável por ter $0$ IPs utilizáveis, enquanto o `/31` comporta 1 host utilizável.

e) Nenhuma das alternativas anteriores

---

**Questão 08.**
Para configurar manualmente a interface de rede de um computador no Packet Tracer, é preciso converter o prefixo CIDR `/19` para a máscara de sub-rede em notação decimal pontuada. Qual alternativa apresenta corretamente essa máscara?

a) `255.255.192.0`

b) `255.255.240.0`

c) `255.255.248.0`

d) `255.255.252.0`

e) Nenhuma das alternativas anteriores

---

**Questão 09.**
Considerando as equações que relacionam o prefixo CIDR ao número de redes possíveis ($R = 2^{\text{CIDR}}$) e de hosts utilizáveis por rede ($H = 2^h - 2$), uma arquitetura baseada no prefixo `/20` permite construir:

a) $2^{12}$ redes distintas, comportando $2^{20} - 2$ endereços utilizáveis para hosts em cada rede.

b) $2^{20}$ redes distintas, comportando $2^{12} - 2$ endereços utilizáveis para hosts em cada rede.

c) $2^{20} - 2$ redes distintas, comportando $2^{12}$ endereços utilizáveis para hosts em cada rede.

d) $2^{12} - 2$ redes distintas, comportando $2^{20}$ endereços utilizáveis para hosts em cada rede.

e) Nenhuma das alternativas anteriores

---

**Questão 10.**
Dois computadores estão configurados com a máscara de sub-rede `255.255.0.0`. Para que ambos pertençam à mesma rede lógica e possam comunicar-se sem roteador, é necessário que seus endereços IPv4:

a) possuam exatamente os mesmos valores nos dois últimos octetos, variando apenas nos dois primeiros.

b) apresentem bits iguais a 0 nos 16 primeiros bits e bits iguais a 1 nos 16 últimos bits.

c) compartilhem apenas o primeiro octeto idêntico, pois os três últimos identificam os hosts.

d) possuam os mesmos valores nos dois primeiros octetos, variando apenas nos dois últimos octetos.

e) Nenhuma das alternativas anteriores

---

**Questão 11.**
Sobre o modelo histórico de endereçamento IPv4 baseado em classes e os blocos de endereços reservados descritos no material, assinale a alternativa correta.

a) As classes D e E destinam-se, respectivamente, ao endereçamento unicast de redes pequenas e ao tráfego multicast.

b) O bloco `127.0.0.0/8` é reservado para broadcast externo entre roteadores de borda conectados à Internet.

c) A classe B utiliza prefixo `/16` com máscara `255.255.255.0` e destina-se exclusivamente ao uso experimental.

d) O bloco `0.0.0.0/8` corresponde à classe A padrão utilizada para atribuir endereços IP válidos a hosts de grandes redes.

e) Nenhuma das alternativas anteriores

---

**Questão 12.**
O sistema tradicional de classes de endereços IPv4 foi substituído pelo CIDR (*Classless Inter-Domain Routing*). A principal razão técnica para essa substituição reside no fato de que o CIDR:

a) permite controlar a quantidade de IPs de hosts e de redes criadas, evitando o desperdício de endereços IPv4.

b) elimina a necessidade de máscaras de sub-rede e de endereços de broadcast nas redes locais modernas.

c) expande o tamanho do cabeçalho IPv4 de 32 para 128 bits, equiparando-o à capacidade do IPv6.

d) habilita o uso das classes D e E para atribuir endereços unicast válidos a computadores domésticos.

e) Nenhuma das alternativas anteriores

---

**Questão 13.**
Uma instituição recebeu o bloco `192.168.10.0/24` e precisa segmentá-lo em pelo menos 6 sub-redes distintas de mesmo tamanho. Aplicando o método de empréstimo de bits de host, qual será o novo prefixo CIDR e quantos endereços IP utilizáveis cada sub-rede comportará?

a) Prefixo `/26`, comportando 62 endereços IP utilizáveis por sub-rede.

b) Prefixo `/27`, comportando 32 endereços IP utilizáveis por sub-rede.

c) Prefixo `/27`, comportando 30 endereços IP utilizáveis por sub-rede.

d) Prefixo `/28`, comportando 14 endereços IP utilizáveis por sub-rede.

e) Nenhuma das alternativas anteriores

---

**Questão 14.**
Ao subdividir uma rede `/24` emprestando sucessivamente mais bits da parte de host (passando de `/25` para `/30`), observa-se uma relação estrutural entre o prefixo CIDR, a quantidade de sub-redes e o total de hosts por sub-rede. Essa relação caracteriza-se pelo fato de que:

a) o aumento do prefixo CIDR reduz tanto a quantidade de sub-redes criadas quanto o número de hosts por sub-rede.

b) quanto mais sub-redes são criadas pelo empréstimo de bits, menor é a quantidade de hosts suportada em cada sub-rede.

c) o número de hosts utilizáveis por sub-rede dobra a cada bit adicional emprestado da parte de host.

d) a soma entre a quantidade de sub-redes e a quantidade de hosts utilizáveis permanece constante em 254.

e) Nenhuma das alternativas anteriores

---

**Questão 15.**
Ao dividir a rede `192.168.1.0/24` em quatro sub-redes `/26`, um técnico tenta atribuir o IP `192.168.1.128` a um computador e o IP `192.168.1.191` à interface do roteador que atende a terceira sub-rede. Sobre essas atribuições, conclui-se que:

a) ambas são válidas, pois pertencem ao intervalo utilizável da terceira sub-rede (`192.168.1.128` a `192.168.1.191`).

b) apenas `192.168.1.128` é válido para o computador, enquanto `192.168.1.191` é inválido por ser o endereço de rede.

c) apenas `192.168.1.191` é válido para o roteador, pois roteadores podem utilizar endereços de broadcast como gateway.

d) ambas são inválidas para dispositivos, pois correspondem ao endereço de rede e ao broadcast da terceira sub-rede.

e) Nenhuma das alternativas anteriores

---

**Questão 16.**
Um laboratório de informática possuirá 60 computadores de alunos, 2 servidores, 1 interface de gerenciamento de switch e 1 interface de roteador, todos na mesma sub-rede. Para evitar desperdício de endereços e atender a todos os equipamentos, qual prefixo CIDR deve ser escolhido?

a) `/25`, pois fornece 126 IPs utilizáveis, enquanto o `/26` comporta 62, valor insuficiente para os 64 equipamentos.

b) `/26`, pois oferece 64 endereços utilizáveis, comportando exatamente os 64 equipamentos sem desperdício.

c) `/27`, pois fornece 30 endereços utilizáveis e desconsidera o roteador e o switch na contagem de IPs.

d) `/24`, pois é o único prefixo capaz de endereçar simultaneamente servidores, switches gerenciáveis e roteadores.

e) Nenhuma das alternativas anteriores

---

**Questão 17.**
Considere a sub-rede `192.168.1.0/27`. Caso um administrador divida essa sub-rede ao meio para criar duas sub-redes iguais menores, qual será a configuração resultante da segunda sub-rede obtida?

a) Prefixo `/28`, endereço de rede `192.168.1.32` e endereço de broadcast `192.168.1.63`.

b) Prefixo `/26`, endereço de rede `192.168.1.16` e endereço de broadcast `192.168.1.31`.

c) Prefixo `/28`, endereço de rede `192.168.1.16` e faixa de hosts utilizáveis de `.16` a `.30`.

d) Prefixo `/28`, endereço de rede `192.168.1.15` e endereço de broadcast `192.168.1.31`.

e) Nenhuma das alternativas anteriores

---

**Questão 18.**
Conforme a RFC 1918 e os padrões administrados pela IANA, determinados blocos IPv4 são reservados para redes internas e não são alcançáveis diretamente pela Internet pública. Assinale a alternativa que contém exclusivamente endereços pertencentes aos blocos privados definidos no material.

a) `10.25.4.1`, `172.32.10.5` e `192.168.0.10`

b) `10.254.1.8`, `172.20.15.4` e `192.168.100.50`

c) `127.0.0.1`, `172.16.0.1` e `192.168.1.1`

d) `8.8.8.8`, `10.0.0.1` e `192.168.1.100`

e) Nenhuma das alternativas anteriores

---

**Questão 19.**
Um computador interno com IP `192.168.1.100` solicita uma página web a um servidor externo (`8.8.8.8`) através de um roteador configurado com NAT. Sobre a sequência de ações executadas pelo roteador nesse processo, é correto afirmar que ele:

a) substitui o endereço IP de destino pelo seu próprio endereço público e descarta o pacote ao receber a resposta externa.

b) converte o endereço MAC privado do computador em um endereço IPv6 público antes de encaminhar o quadro à Internet.

c) encaminha o pacote mantendo o IP de origem `192.168.1.100` intacto para que o servidor externo responda diretamente ao host.

d) substitui o IP de origem privado pelo seu IP público, registra a associação em uma tabela de tradução e reencaminha a resposta ao host interno.

e) Nenhuma das alternativas anteriores

---

**Questão 20.**
Embora o protocolo IPv6 tenha sido projetado para solucionar definitivamente a escassez de endereços IPv4, o mecanismo de NAT permanece amplamente empregado nas redes atuais. Segundo o material estudado, essa permanência justifica-se porque:

a) o NAT possui capacidade nativa de converter pacotes IPv4 diretamente em quadros IPv6 de 128 bits sem perda de desempenho.

b) os blocos privados da RFC 1918 oferecem mais endereços disponíveis do que o espaço de endereçamento de $2^{128}$ do IPv6.

c) a transição para o IPv6 ocorre de forma lenta, pois muitos dispositivos ainda utilizam IPv4 e a migração exige atualizações de hardware e software.

d) o protocolo HTTP utilizado por servidores web públicos opera exclusivamente sobre endereços IPv4 traduzidos via NAT.

e) Nenhuma das alternativas anteriores

---

## Gabarito

Veja o arquivo [5_gabarito](./5_gabarito.md) para conferir as respostas dos exercícios acima.