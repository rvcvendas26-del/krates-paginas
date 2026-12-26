# 26/12/2026: conteúdo próprio por bairro (peça x tipo de lugar, distância, perguntas locais).
# Só fatos confirmados da Krates: bordado a partir de 3 peças, DTF/silk a partir de 5, prévia antes,
# nota fiscal, até 5 dias úteis, retirada na fábrica em Guarulhos ou envio.
# tipos: c centro, r residencial, p predios, g galpoes, n condominios, s chacara e serra
TP={
'uniforme-empresa':{
 'c':'No comércio de centro, o pedido mais comum é polo para quem fica no balcão e camiseta para quem fica no estoque, as duas com a mesma logo. Loja que abre aos sábados costuma pedir duas peças por pessoa, para revezar na lavagem.',
 'r':'No bairro, quem mais pede uniforme é o comércio de rua: mercadinho, padaria, salão, oficina e pet shop. Normalmente são pedidos de 3 a 10 peças, e a gente faz a partir de 3 no bordado.',
 'p':'Em região de prédios, escritório, clínica e imobiliária costumam escolher polo bordada, que fica arrumada na recepção e aguenta lavagem toda semana sem perder a cor da logo.',
 'g':'Em área de galpão, o uniforme trabalha pesado: conferente, operador e motorista usam a peça o dia inteiro. Aqui o bordado faz diferença, porque não descasca com suor nem com lavagem industrial.',
 'n':'Em região de condomínio empresarial, o pedido mais comum é polo para a equipe que atende cliente e camiseta para a equipe de apoio, tudo com a mesma logo para parecer um time só.',
 's':'Em região de chácara e sítio, quem pede uniforme é pousada, haras, buffet de eventos e comércio de estrada. Camiseta e boné com a logo resolvem a equipe que trabalha ao ar livre.'},
'polo-bordada':{
 'c':'No centro, a polo bordada é a escolha de loja, ótica, farmácia e escritório de contabilidade, porque deixa o atendente arrumado sem o custo de camisa social.',
 'r':'No bairro, a polo bordada aparece muito em salão, barbearia, autoescola e clínica de estética, para a equipe parecer mais profissional sem ficar formal demais.',
 'p':'Com muito prédio comercial por perto, a polo bordada é o uniforme mais pedido para recepção, corretores e equipe de consultório. Logo no peito e, se quiser, nome bordado na manga.',
 'g':'Em área de galpão, a polo é usada por supervisor, líder de turno e equipe administrativa, enquanto a operação vai de camiseta. A gente borda a mesma logo nas duas peças.',
 'n':'Em condomínio empresarial, a polo bordada costuma ser o padrão da empresa inteira. Dá para pedir em várias cores e manter a logo igual em todas.',
 's':'Em pousada, restaurante de estrada e espaço de eventos, a polo bordada deixa a equipe de atendimento identificada para o hóspede e o convidado.'},
'camiseta-personalizada':{
 'c':'No centro, camiseta personalizada sai muito para inauguração, promoção de loja e equipe de entrega. Para arte colorida, a estampa DTF resolve; para logo simples, o bordado dura mais.',
 'r':'No bairro, a camiseta personalizada é pedida para igreja, time de várzea, festa de família, escola e comércio de rua. Bordada a partir de 3 peças ou estampada a partir de 5.',
 'p':'Em região de prédios, a camiseta personalizada costuma ser para evento da empresa, corrida, ação de marketing e equipe de apoio. Logo no peito e frase nas costas é o pedido mais comum.',
 'g':'Em área de galpão, a camiseta é o uniforme da operação: precisa ser confortável, aguentar o dia todo e ter a logo visível. Cores escuras como preto e marinho escondem melhor a sujeira.',
 'n':'Em condomínio, a camiseta personalizada aparece em evento de fim de ano, festa junina, corrida e equipe de manutenção.',
 's':'Em chácara e sítio, a camiseta personalizada é pedida para festa, retiro, encontro de família e equipe de eventos ao ar livre.'},
'bone-personalizado':{
 'c':'No centro, boné bordado sai para equipe de entrega, estacionamento e promoção de loja. É barato de distribuir e a logo fica à vista na rua.',
 'r':'No bairro, boné personalizado é pedido para time, igreja, oficina e festa. O dad hat de aba curva é o mais procurado para o dia a dia.',
 'p':'Em região de prédios, o boné costuma ser brinde para cliente e kit de evento corporativo, junto com a camiseta.',
 'g':'Em área de galpão e pátio, o boné protege do sol a equipe que trabalha fora. O trucker, com tela atrás, é mais fresco para quem fica no pátio.',
 'n':'Em condomínio, o boné é pedido para portaria, jardinagem e equipe de manutenção que trabalha ao ar livre.',
 's':'Em sítio e chácara, o boné é peça de trabalho de verdade, por causa do sol. O bordado aguenta sol e suor sem desbotar.'},
'moletom-personalizado':{
 'c':'No centro, o moletom personalizado é pedido para equipe que abre a loja cedo e para presente de fim de ano dos funcionários.',
 'r':'No bairro, moletom com a logo sai muito para turma de escola, igreja e time, principalmente careca ou canguru com capuz.',
 'p':'Em região de prédios, o moletom bordado vira peça de equipe em escritório com ar condicionado forte e presente de fim de ano.',
 'g':'Em área de galpão, câmara fria e turno da madrugada pedem moletom no uniforme. Bordado no peito, que não racha como estampa barata.',
 'n':'Em condomínio, o moletom é pedido para portaria do turno da noite e para presentear a equipe no fim do ano.',
 's':'Perto da serra, onde esfria mais cedo, moletom personalizado é pedido para equipe de pousada, haras e eventos.'},
'bordado-de-logo':{
 'c':'No centro, a maioria dos pedidos de bordado é logo de loja e de escritório no peito da polo, com nome do funcionário na manga.',
 'r':'No bairro, a gente borda muita logo de comércio local, igreja e time. Mande até uma foto da logo que a gente prepara a matriz.',
 'p':'Em região de prédios, o bordado mais pedido é logo de clínica, consultório e empresa de serviços, em polo e jaleco de tecido compatível.',
 'g':'Em área de galpão, o bordado precisa aguentar lavagem pesada. A gente borda logo de transportadora e indústria em polo, camiseta e boné.',
 'n':'Em condomínio empresarial, o bordado de logo costuma ir em polo e boné da equipe toda, com a mesma matriz para todos os pedidos futuros.',
 's':'Em região de chácara, a gente borda logo de pousada, haras e espaço de eventos em camiseta, polo e boné.'}}
# alternativas para os textos de palavra-chave (escolhidas por bairro, para não repetir igual em todas as páginas)
KT2={
'uniforme-empresa':['A Krates fabrica uniforme em Guarulhos e atende {em}. Você manda a logo e aprova a prévia antes de qualquer peça ser produzida.',
 'O bordado é feito na nossa própria bordadeira, com a matriz montada aqui. Quem atende você no WhatsApp é quem produz.',
 'Logo bordada é linha costurada no tecido, então não descasca nem apaga com o uso e a lavagem.',
 'Equipe pequena também uniformiza: o bordado começa em 3 peças, com nota fiscal no CNPJ.'],
'camiseta-personalizada':['Para quem está {em}, fazemos camiseta bordada a partir de 3 peças e camiseta estampada em DTF a partir de 5.',
 'Pode ser logo no peito, nome nas costas ou arte colorida inteira. Antes de produzir, você recebe a prévia.',
 'Serve para igreja, time, festa, inauguração e ação de marketing. Diga a data do evento e a gente confirma o prazo.',
 'O bordado dura mais; o DTF aceita degradê e muitas cores. A gente indica o que fica melhor na sua arte.'],
'polo-bordada':['Camisa polo com a logo bordada no peito para empresas {em}, com opção de bordar também a manga e as costas.',
 'É o uniforme preferido de loja, clínica, escritório e atendimento, porque fica arrumado e dura bastante.',
 'Você escolhe a cor da polo; o bordado segue as cores da sua logo e você confere tudo na prévia.',
 'Pedido a partir de 3 peças, pronto em até 5 dias úteis depois da arte aprovada.'],
'bone-personalizado':['Boné com a logo bordada para quem está {em}: dad hat de aba curva ou trucker com tela atrás.',
 'Tamanho único com regulagem atrás, então você só escolhe a cor e quantos quer.',
 'Muito pedido para equipe de rua, entrega, brinde e evento. O bordado aguenta sol e suor.',
 'Antes de bordar, você recebe a prévia de como a logo fica na frente do boné.'],
'moletom-personalizado':['Moletom personalizado para quem está {em}: careca ou canguru com capuz, com a logo bordada.',
 'Para turno da madrugada, câmara fria e trabalho na rua, o moletom entra no uniforme da equipe.',
 'Também sai muito para turma, formatura, igreja e presente de fim de ano.',
 'O bordado no moletom não racha nem desbota como estampa barata.'],
'bordado-de-logo':['Bordamos a logo da sua empresa para quem está {em}, em máquina de 10 agulhas e com matriz feita por nós.',
 'A logo pode vir em PNG, PDF ou foto. A gente monta a matriz e mostra a prévia antes de bordar.',
 'O bordado é costurado no tecido: não descasca, não desbota e deixa a marca com cara de empresa séria.',
 'A partir de 3 peças, entregues já bordadas.']}
# segmentos que mais combinam com cada tipo de lugar (chaves de SEG)
SEGT={'c':['loja','restaurante','lanchonete','barbearia','clinica'],
 'r':['igreja','barbearia','salao-de-beleza','oficina-mecanica','pet-shop','familia'],
 'p':['clinica','academia','equipe-de-vendas','condominio','escola'],
 'g':['transportadora','empresa','construtora','delivery','oficina-mecanica'],
 'n':['empresa','condominio','academia','equipe-de-vendas','evento'],
 's':['evento','familia','restaurante','igreja','construtora']}
TIPON={'c':'região de comércio','r':'bairro residencial','p':'região de prédios','g':'região de galpões e indústrias','n':'região de condomínios','s':'região de chácaras e sítios'}
