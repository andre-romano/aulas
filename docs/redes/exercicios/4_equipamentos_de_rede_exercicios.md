
# Exercícios - Equipamentos de Rede

**Sumário**:
- [Exercícios - Equipamentos de Rede](#exercícios---equipamentos-de-rede)
  - [Caderno de Questões](#caderno-de-questões)
  - [Gabarito](#gabarito)

## Caderno de Questões

**Instrução:** Assinale uma única alternativa em cada questão.

--- 

**Questão 01**.
Ao receber um quadro Ethernet proveniente do meio físico, uma placa de rede (NIC) executa procedimentos específicos antes de repassar os dados ao sistema operacional. Entre as funções atribuídas à NIC, inclui-se:

a) consultar a tabela de roteamento local para selecionar a interface de saída mais rápida.

b) verificar a integridade do quadro por meio de algoritmos CRC e decidir seu encaminhamento ou descarte pelo MAC de destino.

c) converter ondas eletromagnéticas em pacotes IP de camada 3 utilizando o protocolo DHCP.

d) atribuir endereços MAC aleatórios aos switches conectados para prevenir colisões em enlaces full-duplex.

e) Nenhuma das alternativas anteriores

--- 

**Questão 02**.
Um administrador observa que dois smartphones de um mesmo fabricante apresentam o prefixo `A4:5E:60` em suas placas, mas exibem endereços MAC distintos a cada nova rede Wi-Fi à qual se conectam. Esse comportamento ocorre porque:

a) o endereço MAC possui 32 bits, sendo os 6 dígitos iniciais reservados ao fabricante e os 6 finais alterados pelo access point.

b) o identificador OUI corresponde aos últimos 6 dígitos hexadecimais, enquanto os primeiros 6 dígitos mudam dinamicamente conforme o BSSID.

c) o endereço físico gravado na placa de rede é permanentemente sobrescrito pelo roteador wireless para evitar ataques de spoofing.

d) embora os 6 primeiros dígitos identifiquem o fabricante (OUI), o sistema operacional pode alterar logicamente o MAC para preservar a privacidade.

e) Nenhuma das alternativas anteriores

--- 

**Questão 03**.
Uma estação equipada com placa de rede de 10 Gbps foi interligada a uma porta de 1 Gbps de um switch corporativo por meio de um cabo limitado a 100 Mbps. Considerando a negociação de enlace, conclui-se que:

a) a vazão efetiva da comunicação ficará limitada a 100 Mbps, pois o componente mais lento do caminho determina a velocidade.

b) a comunicação operará a 1 Gbps, prevalecendo a média aritmética negociada entre a placa de rede e a porta do switch.

c) a conexão atingirá 10 Gbps assim que a sinalização laranja de negociação no Packet Tracer indicar transmissão full-duplex.

d) o switch converterá automaticamente os sinais elétricos de 100 Mbps para 10 Gbps por meio do algoritmo CRC da NIC.

e) Nenhuma das alternativas anteriores

--- 

**Questão 04**.
Em um laboratório com 4 computadores interligados por 1 hub, o computador A transmite um quadro destinado exclusivamente ao computador B. Sobre o comportamento dos equipamentos envolvidos nessa transmissão, assinale a alternativa correta.

a) O hub consulta sua tabela de endereços MAC e encaminha o quadro apenas para a porta conectada ao computador B.

b) O hub envia os sinais elétricos para todas as portas, inclusive de volta pela porta de entrada do computador A.

c) Os computadores C e D recebem os sinais na camada 3 e descartam o pacote após verificar que o IP de destino não lhes pertence.

d) O hub segmenta o meio físico em quatro domínios de colisão independentes, permitindo transmissões simultâneas sem interferência.

e) Nenhuma das alternativas anteriores

--- 

**Questão 05**.
Os mecanismos CSMA/CD e CSMA/CA foram desenvolvidos para lidar com colisões em meios compartilhados, mas operam de maneiras distintas em redes cabeadas half-duplex e sem fio. Uma diferença técnica fundamental entre ambos é que no:

a) CSMA/CD o transmissor aguarda um tempo aleatório antes de iniciar o envio e depende de pacotes ACK para confirmar a entrega.

b) CSMA/CA a interface monitora o meio durante a transmissão e interrompe imediatamente o sinal ao detectar uma colisão física.

c) CSMA/CA o dispositivo aguarda um tempo aleatório antes de transmitir e depende de pacotes ACK para confirmar o sucesso do envio.

d) CSMA/CD a ausência de confirmação ACK faz com que o hub retransmita o quadro após dobrar a velocidade da placa de rede.

e) Nenhuma das alternativas anteriores

--- 

**Questão 06**.
Nas redes locais modernas, os hubs foram praticamente substituídos pelos switches. Essa substituição ocorreu porque os switches:

a) operam na camada física repetindo quadros em broadcast para evitar a necessidade de tabelas de endereçamento.

b) isolam cada porta em um domínio de colisão separado e suportam comunicação full-duplex sem colisões.

c) eliminam o uso de endereços MAC na rede local ao encaminhar quadros exclusivamente pelos endereços IP de destino.

d) utilizam o protocolo CSMA/CD em todas as portas para coordenar transmissões half-duplex simultâneas.

e) Nenhuma das alternativas anteriores

--- 

**Questão 07**.
Um switch recém-ligado possui 4 computadores conectados às portas 1, 2, 3 e 4, mas sua tabela CAM (*Content Addressable Memory*) ainda está vazia. Quando o computador na porta 1 envia um quadro destinado ao computador na porta 3, o switch:

a) encaminha o quadro para todas as portas, exceto a porta 1, até aprender o endereço MAC associado ao dispositivo de destino.

b) descarta o quadro imediatamente e solicita ao roteador da rede que informe o endereço MAC correspondente à porta 3.

c) envia o quadro exclusivamente pela porta 3 após consultar o identificador OUI gravado na interface de origem.

d) replica o quadro para todas as portas, incluindo a porta 1, atualizando sua tabela de roteamento de camada 3.

e) Nenhuma das alternativas anteriores

--- 

**Questão 08**.
Uma instituição de ensino precisa segmentar sua rede local em VLANs, habilitar o protocolo Spanning Tree (STP) e monitorar o tráfego das portas via SNMP. Para que isso seja possível, é preciso utilizar um switch:

a) não gerenciável (*unmanaged*), configurado automaticamente em modo *plug and play* por meio de cabo coaxial.

b) não gerenciável (*unmanaged*), acessado exclusivamente via interface web após atribuição de endereço IP em cada porta física.

c) gerenciável (*managed*), cuja configuração de VLANs e STP ocorre apenas fisicamente, sem suporte a linha de comando (CLI).

d) gerenciável (*managed*), administrado via interface web, CLI ou protocolo específico por meio de cabo Ethernet ou conexão serial.

e) Nenhuma das alternativas anteriores

--- 

**Questão 09**.
Um switch PoE (*Power over Ethernet*) de 24 portas possui orçamento máximo de potência de 370 W. O administrador pretende conectar a esse switch 12 access points que consomem 15 W cada e 6 câmeras IP que consomem 30 W cada, utilizando cabos Ethernet com conectores RJ-45. Com base nesse cenário, é correto afirmar que:

a) o switch não poderá alimentar todos os dispositivos simultaneamente, pois o consumo total atingirá 450 W, ultrapassando o limite de 370 W.

b) embora a potência de 360 W esteja dentro do limite de 370 W, a tecnologia PoE exige cabos de alimentação elétrica separados dos cabos Ethernet.

c) o switch alimentará apenas os 12 access points, pois câmeras IP não são compatíveis com alimentação via PoE sobre conectores RJ-45.

d) o switch suportará todos os 18 dispositivos consumindo exatamente 370 W, esgotando integralmente sua capacidade energética sem margem restante.

e) Nenhuma das alternativas anteriores

--- 

**Questão 10**.
Um computador na rede `192.168.1.0/24` envia dados para um servidor localizado na rede `10.0.0.0/8`, interligadas por um roteador. Sobre a atuação do computador e do roteador nesse encaminhamento, assinale a afirmação correta.

a) O computador consulta a tabela CAM local, descobre o endereço MAC do servidor remoto e envia o quadro diretamente à rede `10.0.0.0/8`.

b) O roteador precisa aprender previamente o endereço MAC do servidor na rede `10.0.0.0/8` antes de consultar sua tabela de roteamento.

c) O computador verifica que o destino está em outra rede e envia o pacote ao gateway padrão, que desencapsula o quadro até a camada 3 para roteá-lo.

d) O gateway padrão configurado no computador deve corresponder ao endereço IP da interface do roteador conectada à rede `10.0.0.0/8`.

e) Nenhuma das alternativas anteriores

--- 

**Questão 11**.
Em uma infraestrutura corporativa segmentada em duas sub-redes distintas por um roteador, um administrador analisa o comportamento do tráfego de broadcast e avalia a possibilidade de usar um switch como gateway padrão. Nesse cenário, é correto afirmar que:

a) switches não podem atuar como gateway padrão por não operarem na camada 3, e roteadores não encaminham broadcasts entre redes diferentes.

b) switches podem atuar como gateway padrão quando configurados com inundação de quadros (*flooding*) entre sub-redes distintas.

c) roteadores encaminham quadros de broadcast recebidos em uma interface para todas as demais redes conectadas em sua tabela CAM.

d) tanto switches quanto roteadores operam na camada 3 para encaminhar pacotes entre redes diferentes por meio de tabelas de roteamento.

e) Nenhuma das alternativas anteriores

--- 

**Questão 12**.
Um roteador residencial (SOHO) integra em um único aparelho as funções de roteamento, switch Ethernet, Wi-Fi, servidor DHCP e servidor DNS. Condierando a teoria de redes acerca das camadas do modelo OSI, é correto afirmar que:

a) DHCP e DNS são protocolos de camada 2 implementados diretamente no hardware do switch para atribuir endereços MAC aos hosts.

b) equipamentos de rede puros operam nas camadas L2 e L3, enquanto DHCP e DNS são serviços da camada de aplicação que dependem de TCP ou UDP.

c) os serviços DHCP e DNS dispensam sistema operacional e portas de transporte, pois são encapsulados exclusivamente em quadros Ethernet sem IP.

d) o modelo IP separa as camadas de sessão, apresentação e aplicação em três níveis distintos, ao contrário do modelo OSI que as unifica.

e) Nenhuma das alternativas anteriores

--- 

**Questão 13**.
Para ilustrar o percurso dos dados desde a rede até um programa específico em execução no computador de destino, o material de apoio compara a comunicação de rede à entrega de correspondências em um prédio. Nessa correspondência técnica entre a analogia e as camadas do modelo, afirma-se corretamente que:

a) o endereço IP representa o número do apartamento (camada de transporte), responsável por identificar o programa de destino.

b) a porta de destino corresponde ao endereço do prédio (camada de rede), utilizada pelo roteador para escolher a interface de saída.

c) o endereço MAC representa o sistema operacional do computador (porteiro), encarregado de desencapsular o conteúdo da aplicação.

d) o conteúdo de interesse do programa está contido na camada de enlace (L2), enquanto o quadro Ethernet pertence à camada de aplicação.

e) Nenhuma das alternativas anteriores

--- 

**Questão 14**.
Em um campus universitário, 3 access points (APs) foram instalados em blocos distintos anunciando o mesmo SSID `IFBA-Alunos` para ampliar a cobertura sem fio. Ao deslocar-se pelo campus com um notebook, um estudante observa a troca de conexão entre os equipamentos. Esse comportamento pode ser explicado por qual afirmação abaixo?

a) todos os access points compartilham o mesmo BSSID e o mesmo endereço MAC, fazendo com que o notebook escolha o canal de menor frequência.

b) valores de sinal próximos a `-90 dBm` indicam potência máxima de transmissão, enquanto valores acima de `-30 dBm` provocam desconexão.

c) embora compartilhem o mesmo SSID, cada access point possui um BSSID próprio, e o notebook conecta-se ao que apresentar o sinal mais forte.

d) uma rede Wi-Fi admite apenas um único SSID por infraestrutura física, impedindo a criação de redes separadas para visitantes e professores.

e) Nenhuma das alternativas anteriores

--- 

**Questão 15**.
Um técnico deseja expandir a cobertura Wi-Fi de uma empresa que já possui um roteador central responsável pelo roteamento IP, servidor DHCP, NAT e firewall. Caso instale um AP dedicado em vez de um roteador wireless multifuncional, esse access point:

a) executará nativamente tradução de endereços (NAT) e roteamento entre sub-redes IP distintas antes de repassar os dados ao switch.

b) atuará como servidor DHCP primário da rede sem fio, mas será incapaz de interconectar dispositivos Wi-Fi à rede cabeada Ethernet.

c) aplicará regras de firewall de camada 3 sobre os pacotes sem fio, dispensando o uso de qualquer equipamento cabeado na rede.

d) disponibilizará o acesso Wi-Fi e interconectará os clientes sem fio à rede Ethernet cabeada, sem executar roteamento IP, NAT ou DHCP.

e) Nenhuma das alternativas anteriores

--- 

**Questão 16**.
Em redes de acesso que utilizam meios como linhas telefônicas DSL, cabos coaxiais, enlaces de satélite ou fibra óptica, os modems desempenham um papel essencial na comunicação entre o usuário e o provedor. De acordo com o material, a função fundamental de um modem consiste em:

a) modular sinais digitais em analógicos para transmissão pelo meio físico e demodular sinais analógicos recebidos em digitais.

b) traduzir endereços IP privados em públicos por meio de tabelas de estado para permitir o acesso simultâneo à Internet.

c) encaminhar quadros Ethernet entre portas locais com base na tabela CAM de endereços físicos dos computadores conectados.

d) filtrar conexões externas não autorizadas inspecionando portas TCP/UDP de origem e destino antes da entrega ao sistema operacional.

e) Nenhuma das alternativas anteriores

--- 

**Questão 17**.
Em implantações residenciais de Internet por fibra óptica baseadas na arquitetura FTTH (*Fiber to the Home*), instala-se uma ONU (*Optical Network Unit*) nas dependências do assinante. Sobre esse equipamento e sua nomenclatura, assinale a afirmação correta.

a) A ONU converte sinais elétricos provenientes de cabos coaxiais em ondas de rádio para transmissão até a central do provedor.

b) A ONU recebe sinais ópticos (luz visível) da fibra, converte-os em sinais digitais binários e é frequentemente chamada de ONT no lado do assinante.

c) O termo ONT designa exclusivamente switches corporativos de camada 3 incapazes de oferecer portas Ethernet ou telefonia ao usuário.

d) Nas redes FTTH, a fibra óptica encerra-se no poste externo, cabendo à ONU modular o sinal analógico sobre pares telefônicos discados.

e) Nenhuma das alternativas anteriores

--- 

**Questão 18**.
Uma empresa configurou seu firewall com as seguintes regras: (1) permitir tráfego da rede interna para a Internet na porta `443/TCP`; (2) permitir tráfego da Internet para o Servidor Web na porta `443/TCP`; (3) bloquear qualquer tráfego da Internet para os PCs dos usuários; (4) permitir tráfego da rede administrativa para os servidores na porta `22/TCP`. Considerando o funcionamento dos firewalls, assinale a alternativa correta.

a) O firewall permitirá que um host externo na Internet inicie uma conexão na porta `22/TCP` diretamente com os servidores internos.

b) O firewall bloqueará o acesso de computadores da rede interna a sites seguros na Internet que operem na porta `443/TCP`.

c) Os firewalls analisam exclusivamente os endereços MAC de origem e destino dos quadros Ethernet, ignorando portas TCP/UDP e protocolos.

d) Um computador externo na Internet conseguirá estabelecer acesso remoto aos PCs internos desde que utilize o protocolo UDP em vez de TCP.

e) Nenhuma das alternativas anteriores

--- 

**Questão 19**.
Ao planejar a segurança de uma infraestrutura computacional, o administrador combina diferentes tipos de firewalls para proteger tanto o perímetro quanto as estações individuais. Sobre a distinção entre firewall de rede e firewall de host, é correto afirmar que:

a) o firewall de host é instalado em um ponto central de interconexão para filtrar o tráfego entre múltiplas sub-redes distintas.

b) o firewall de rede é executado exclusivamente dentro do sistema operacional de cada estação cliente, como o *Windows Defender Firewall*.

c) o firewall de rede controla o tráfego entre máquinas e redes em um ponto de interconexão, enquanto o firewall de host executa no próprio dispositivo.

d) ferramentas como o `nftables` no Linux e o *Windows Defender Firewall* são exemplos exclusivos de equipamentos físicos dedicados de perímetro.

e) Nenhuma das alternativas anteriores

--- 

**Questão 20**.
Após um incidente em que um código malicioso infectou uma estação de trabalho (PC) e tentou disseminar-se para outros computadores da rede local, a equipe de TI avaliou o papel do firewall e do antivírus instalados. Nesse contexto, a atuação dessas ferramentas é complementar, pois:


a) o firewall identifica e remove arquivos maliciosos armazenados no disco local, enquanto o antivírus bloqueia portas TCP não autorizadas.

b) ambos desempenham exatamente a mesma função de inspeção de pacotes de rede, tornando dispensável o uso simultâneo dos dois mecanismos.

c) o antivírus impede o tráfego de rede malicioso entre roteadores de borda, cabendo ao firewall desinfetar programas executáveis nos hosts.

d) o firewall controla as comunicações para evitar que o malware se propague pela rede, enquanto o antivírus detecta e remove a ameaça no dispositivo.

e) Nenhuma das alternativas anteriores

---

## Gabarito

Veja o arquivo [4_gabarito](./4_gabarito.md) para conferir as respostas dos exercícios acima.