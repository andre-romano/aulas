
# Exercícios - Modelos de referência e Encapsulamento

**Sumário**:
- [Exercícios - Modelos de referência e Encapsulamento](#exercícios---modelos-de-referência-e-encapsulamento)
  - [Caderno de Questões](#caderno-de-questões)
  - [Gabarito](#gabarito)

## Caderno de Questões

**Instrução:** Assinale uma única alternativa em cada questão.

---

**Questão 01**
Na arquitetura da Internet baseada no modelo TCP/IP, os protocolos não seguem rigorosamente a divisão de sete camadas do modelo OSI. Sobre o tratamento dado às funcionalidades de sessão e apresentação nesse contexto, assinale a afirmação correta.

a) Essas funcionalidades são eliminadas da comunicação na Internet, tornando impossível criptografar ou sincronizar dados.

b) Não existem camadas separadas de sessão e apresentação no modelo IP, sendo suas funções implementadas pelas aplicações ou por protocolos de outras camadas.

c) A camada de acesso à rede absorve exclusivamente a criptografia, a serialização e o controle de diálogos entre aplicações.

d) O modelo OSI foi criado após o TCP/IP para unificar todas as sete camadas em um único processo indivisível de transmissão.

e) Nenhuma das alternativas anteriores

---

**Questão 02**
Durante o diagnóstico de uma falha de rede, um técnico precisa isolar o problema conforme as responsabilidades definidas pelo modelo OSI. Considerando a função principal de cada camada, verifica-se que:

a) a camada de enlace é responsável pela seleção de rotas entre redes distintas por meio de endereços lógicos.

b) a camada física realiza o controle de fluxo e a ordenação confiável dos bytes trocados entre aplicações.

c) a camada de transporte define as características mecânicas dos conectores e a sinalização óptica nos cabos.

d) a camada de apresentação trata da conversão de formatos, codificação de caracteres, serialização, compressão e criptografia.

e) Nenhuma das alternativas anteriores

---

**Questão 03**
Na camada física do modelo OSI, a transmissão de uma sequência de bits pelo meio físico depende de parâmetros específicos de sinalização e sincronização. De acordo com o material, afirma-se corretamente que:

a) a modulação define quantos bits podem ser transmitidos simultaneamente, enquanto a taxa de transmissão indica quantos bits são enviados por segundo.

b) os bits de sincronização (*start bit* e *stop bit*) são adicionados pela camada de rede para delimitar o início e o fim de um pacote IP.

c) a taxa de transmissão determina quantos bits são transmitidos simultaneamente, enquanto a modulação mede o total de quadros roteados por minuto.

d) a camada física encapsula os cabeçalhos HTTP e TCP antes de converter o segmento diretamente em sinais elétricos no par trançado.

e) Nenhuma das alternativas anteriores

---

**Questão 04**
Um computador transmite dados para outro dispositivo conectado diretamente ao mesmo enlace local por meio de um switch. Sobre a atuação da camada de enlace nesse processo, assinale a alternativa correta.

a) A carga útil (*payload*) do quadro armazena os endereços MAC de origem e destino, enquanto o cabeçalho transporta apenas os dados da aplicação.

b) Os protocolos Ethernet (IEEE 802.3) e Wi-Fi (IEEE 802.11) pertencem à camada física, sendo incapazes de realizar detecção de erros em quadros.

c) O switch encaminha o quadro consultando os endereços IP de origem e destino registrados em sua tabela de roteamento local.

d) A camada de enlace divide os bits recebidos do meio físico em segmentos TCP para garantir a entrega ordenada entre redes diferentes.

e) Nenhuma das alternativas anteriores

---

**Questão 05**
Ao enviar uma mensagem por um cabo metálico de pares trançados, as camadas de enlace e física cooperam para estruturar e transportar a informação. Com base no material, essa cooperação caracteriza-se pelo fato de que:

a) a camada física organiza os endereços MAC no cabeçalho e entrega o pacote pronto para a camada de enlace.

b) a camada de enlace converte os bits em pulsos luminosos, cabendo à camada física verificar a integridade do cabeçalho Ethernet.

c) a camada de enlace organiza os dados em quadros com informações de controle, e a camada física transmite essa sequência de bits pelo meio.

d) ambas as camadas operam exclusivamente com endereçamento lógico IP para permitir o roteamento entre sub-redes distintas.

e) Nenhuma das alternativas anteriores

---

**Questão 06**
O protocolo TCP implementa mecanismos distintos para evitar a perda de pacotes causada tanto pela limitação do dispositivo destinatário quanto pela saturação da infraestrutura de rede. Sobre esses mecanismos, é correto afirmar que:

a) no controle de congestionamento, o receptor informa quantos pacotes consegue processar por vez para limitar o envio pelo transmissor.

b) no controle de fluxo, o receptor informa a quantidade de dados que pode receber, enquanto no controle de congestionamento o transmissor ajusta a taxa com base no RTT e nas perdas.

c) no controle de fluxo, o transmissor estima a capacidade do enlace medindo o tempo de resposta (RTT) e descartando pacotes excedentes.

d) ambos os mecanismos são exclusivos do protocolo UDP, que utiliza números de sequência e pacotes ACK para evitar sobrecarga.

e) Nenhuma das alternativas anteriores

---

**Questão 07**
Para estabelecer e encerrar uma conexão lógica confiável, o protocolo TCP utiliza trocas específicas de mensagens de controle entre cliente e servidor. Assinale a alternativa que descreve corretamente essas sequências.

a) O estabelecimento ocorre pelo *4-way handshake* (SYN, ACK, SYN, ACK) e o encerramento pelo *3-way handshake* (FIN, FIN-ACK, ACK).

b) No *3-way handshake*, o servidor inicia enviando um SYN-ACK, o cliente responde com SYN e o servidor confirma com FIN.

c) No encerramento da conexão, o cliente envia um único pacote FIN e libera imediatamente os recursos sem aguardar resposta do servidor.

d) No *3-way handshake*, trocam-se SYN, SYN-ACK e ACK; no *4-way handshake* de encerramento, trocam-se FIN, ACK, FIN e ACK.

e) Nenhuma das alternativas anteriores

---

**Questão 08**
Um engenheiro de software escolhe entre TCP e UDP ao projetar duas aplicações: um sistema de transferência de arquivos íntegros e uma plataforma de *streaming* de vídeo ao vivo. Considerando as características desses protocolos descritas no material, conclui-se que:

a) o UDP possui cabeçalho menor e dispensa mecanismos de confiabilidade, exigindo menos processamento e favorecendo menor latência no *streaming*.

b) o TCP deve ser usado no *streaming* ao vivo porque não garante ordenação nem exige estabelecimento prévio de conexão.

c) o UDP garante a entrega ordenada dos datagramas por meio de numeração de sequência, reduzindo o uso de CPU e memória.

d) o TCP possui menor sobrecarga de cabeçalho que o UDP, atingindo maior velocidade bruta na transferência de arquivos sem confirmações ACK.

e) Nenhuma das alternativas anteriores

---

**Questão 09**
Compare as funções desempenhadas pelas camadas de rede e de transporte na comunicação entre um cliente web e um servidor remoto. Com base no material, assinale a afirmação correta.

a) A camada de rede estabelece a comunicação direta entre processos de aplicação usando portas TCP, enquanto a camada de transporte roteia pacotes entre redes.

b) O protocolo ICMP atua na camada de transporte para confirmar o recebimento ordenado de segmentos HTTP por meio de pacotes ACK.

c) A camada de transporte seleciona o melhor caminho físico entre roteadores intermediários utilizando os endereços IP de origem e destino.

d) Tanto o IPv4 quanto o IPv6 operam na camada de transporte, diferenciando-se pelo tamanho das portas de origem (32 e 128 bits).

e) Nenhuma das alternativas anteriores

---

**Questão 10**
No modelo TCP/IP utilizado na arquitetura da Internet, os protocolos e serviços distribuem-se conforme a função de cada camada. Associando corretamente os exemplos apresentados no material às respectivas camadas desse modelo, verifica-se que:

a) HTTP, DNS e FTP pertencem à camada de transporte, utilizando portas lógicas para encapsular o *payload* da aplicação.

b) IPv4, IPv6 e ICMP operam na camada de acesso à rede para controlar a transmissão elétrica nos cabos Ethernet.

c) interfaces de rede (NICs), Ethernet, Wi-Fi e fibra óptica integram a camada de acesso à rede, abrangendo funções físicas e de enlace.

d) a consulta de nome DNS e a solicitação DHCP correspondem às PDUs da camada de Internet responsáveis pelo roteamento.

e) Nenhuma das alternativas anteriores

---

**Questão 11**
Um usuário digita o endereço de um site no navegador para carregar uma página web hospedada em um servidor remoto. Sobre a atuação da camada de aplicação nesse cenário, assinale a alternativa correta.

a) Fornece serviços de comunicação diretamente aos programas, permitindo localizar o servidor via DNS e solicitar a página via HTTP sem implementar a transmissão física.

b) Encapsula os endereços MAC e IP no cabeçalho HTTP para que os switches locais encaminhem a requisição web até o servidor.

c) Opera exclusivamente sobre o protocolo UDP na porta 80 para transferir páginas web e arquivos via FTP com garantia de entrega.

d) Exige que o navegador implemente diretamente os sinais ópticos e elétricos da camada física para interpretar o conteúdo HTML recebido.

e) Nenhuma das alternativas anteriores

---

**Questão 12**
Na camada de transporte do modelo TCP/IP, a identificação das aplicações ocorre por meio de portas associadas aos protocolos TCP ou UDP. De acordo com os exemplos explícitos no material, assinale a correspondência correta entre serviço, protocolo de transporte e porta.

a) HTTP utiliza UDP/80; HTTPS utiliza UDP/443; DNS utiliza TCP/53.

b) DNS utiliza TCP/80; HTTP utiliza TCP/443; HTTPS utiliza UDP/53.

c) HTTPS utiliza TCP/80; DNS utiliza TCP/443; HTTP utiliza UDP/53.

d) HTTP utiliza TCP/80; HTTPS utiliza TCP/443; DNS utiliza UDP/53.

e) Nenhuma das alternativas anteriores

---

**Questão 13**
Durante o envio de uma requisição web `GET /index.html HTTP/1.1` usando TCP/IP sobre Ethernet, os dados atravessam as camadas no dispositivo de origem recebendo cabeçalhos sucessivos. Sobre a ordem e o resultado desse encapsulamento, é correto afirmar que:

a) a camada de rede adiciona primeiro os endereços MAC para formar o segmento, que depois recebe o cabeçalho TCP na camada de enlace.

b) o cabeçalho TCP é adicionado aos dados HTTP formando um segmento, que recebe o cabeçalho IP tornando-se um pacote, e depois o cabeçalho Ethernet formando um quadro.

c) o cabeçalho IP é inserido antes do cabeçalho TCP para que o roteador identifique a porta de destino antes de criar o pacote.

d) a camada física recebe diretamente o segmento TCP e adiciona os endereços IP e MAC antes de convertê-lo em ondas de rádio.

e) Nenhuma das alternativas anteriores

---

**Questão 14**
Quando um quadro Ethernet chega à placa de rede do computador de destino, inicia-se o processo de desencapsulamento para que a mensagem alcance o programa destinatário. Sobre esse processo e seus princípios, assinale a alternativa correta.

a) A camada de aplicação remove primeiro o cabeçalho HTTP e entrega os dados brutos à camada física para reconstrução dos bits.

b) A camada de transporte analisa os endereços MAC do quadro para verificar se houve corrupção elétrica durante a passagem pelo cabo.

c) Para processar uma requisição HTTP, o servidor web precisa interpretar os níveis de tensão elétrica do cabeçalho Ethernet.

d) A camada de enlace desencapsula o cabeçalho IP antes de reconstituir o quadro Ethernet recebido da camada física.

e) Nenhuma das alternativas anteriores

---

**Questão 15**
Cada camada da arquitetura de rede manipula uma unidade de dados específica denominada PDU (*Protocol Data Unit*). Associando corretamente a camada, o protocolo ou meio e sua respectiva PDU conforme o material, conclui-se que:

a) na camada de transporte, tanto o TCP quanto o UDP denominam sua PDU exclusivamente como pacote (*packet*).

b) na camada de enlace, a PDU denomina-se segmento (*segment*), enquanto na camada física denomina-se quadro (*frame*).

c) a camada de aplicação manipula dados (*payload*), a de transporte manipula segmento (TCP) ou datagrama (UDP), e a de rede manipula pacote (*packet*).

d) na camada de rede, o protocolo IP encapsula bits brutos diretamente em datagramas para transmissão pelo meio físico.

e) Nenhuma das alternativas anteriores

---

**Questão 16**
Um pacote IP originado no `PC0` atravessa um switch e um roteador até alcançar um servidor em outra rede local, sem uso de NAT. Analisando os cabeçalhos de enlace e de rede ao longo desse percurso, observa-se que:

a) os endereços MAC de origem e destino são substituídos a cada salto no encaminhamento, enquanto os endereços IP de origem e destino permanecem os mesmos.

b) os endereços IP de origem e destino mudam a cada porta de switch atravessada, enquanto os endereços MAC permanecem inalterados até o servidor.

c) tanto os endereços MAC quanto os endereços IP permanecem rigorosamente fixos desde o `PC0` até o servidor, mesmo após passarem pelo roteador.

d) o switch mantém o cabeçalho Ethernet original intacto sem reencapsulamento, enquanto o roteador altera o IP de origem para o seu próprio MAC.

e) Nenhuma das alternativas anteriores

---

**Questão 17**
Equipamentos intermediários de rede também executam operações de desencapsulamento e encapsulamento durante o tráfego de dados. De acordo com o material, para encaminhar corretamente os dados recebidos, um roteador precisa:

a) desencapsular até a camada de aplicação para ler o método HTTP e reencapsular diretamente em bits sem cabeçalho IP.

b) manter o quadro Ethernet original sem desencapsulá-lo, utilizando apenas a porta TCP de destino para selecionar a interface de saída.

c) alterar os números de porta de origem e destino do segmento TCP antes de repassar o quadro ao próximo switch.

d) desencapsular o quadro recebido para analisar o cabeçalho IP e encapsular o pacote em um novo quadro Ethernet para o próximo salto.

e) Nenhuma das alternativas anteriores

---

**Questão 18**
Para explicar como os dados chegam ao programa exato em um computador de destino, o material compara a rede à entrega de correspondências em um prédio. Nessa analogia, o sistema operacional que recebe o pacote e o entrega ao aplicativo correto (como o navegador) equivale ao:

a) carteiro, que utiliza o endereço MAC de destino (número do apartamento) para encaminhar o quadro entre redes diferentes.

b) porteiro, que identifica a aplicação correta no computador de destino por meio da porta de destino (número do apartamento).

c) endereço do prédio, representado pela porta de origem TCP que identifica o roteador responsável pelo encaminhamento.

d) número do apartamento, representado pelo endereço IP de destino que diferencia programas em execução na mesma máquina.

e) Nenhuma das alternativas anteriores

---

**Questão 19**
Um cliente (`128.119.91.53`) abre seu navegador na porta `35466` e envia uma requisição a um servidor web (`74.125.39.99`) na porta `80`. Quando o servidor web envia o pacote de resposta de volta ao cliente, os campos de endereçamento de rede e transporte desse pacote de resposta conterão:

a) IP de origem `128.119.91.53`, porta de origem `35466`, IP de destino `74.125.39.99` e porta de destino `80`.

b) IP de origem `74.125.39.99`, porta de origem `35466`, IP de destino `128.119.91.53` e porta de destino `80`.

c) IP de origem `128.119.91.53`, porta de origem `80`, IP de destino `74.125.39.99` e porta de destino `35466`.

d) IP de origem `74.125.39.99`, porta de origem `80`, IP de destino `128.119.91.53` e porta de destino `80`.

e) Nenhuma das alternativas anteriores

---

**Questão 20**
Ao montar um laboratório no Cisco Packet Tracer para capturar todo o tráfego HTTP bidirecional entre um PC e um servidor ligados a um switch, o aluno observa o comportamento dos *sniffers* e dos pacotes STP (*Spanning Tree Protocol*). De acordo com o material, conclui-se que:

a) um único *sniffer* captura simultaneamente ida e volta sem configuração, enquanto pacotes STP transportam o conteúdo HTML entre o PC e o servidor.

b) os pacotes STP são gerados exclusivamente pelo servidor web para encerrar conexões TCP ociosas junto aos computadores clientes.

c) são necessários dois *sniffers* configurados pela porta de entrada (*Incoming Port*) para capturar ida e volta, e os pacotes STP circulam apenas entre switches.

d) o *sniffer* altera os endereços MAC de origem dos pacotes capturados para evitar loops na camada de aplicação do servidor HTTP.

e) Nenhuma das alternativas anteriores

---

## Gabarito

Veja o arquivo [2_gabarito](./2_gabarito.md) para conferir as respostas dos exercícios acima.