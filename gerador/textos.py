# 30/12/2026: variações de texto para as páginas de peça + lugar (e segmento), escolhidas pelo hash do endereço.
# Objetivo: cada página com texto próprio (Google estava vendo as páginas do mesmo produto como cópia).
# REGRA: só fatos já confirmados da Krates — bordado a partir de 3 peças, DTF/silk a partir de 5, prévia antes,
# nota fiscal, até 5 dias úteis depois da prévia aprovada, sinal + restante na entrega, refaz se sair diferente
# da prévia, bordadeira de 10 agulhas, matriz feita na Krates, retirada na fábrica em Guarulhos ou envio.
# Chaves: {nome} nome da peça, {nomel} em minúsculas, {em} "no Centro", {N} nome do lugar, {km} distância,
# {cid} Guarulhos / São Paulo / a cidade, {v1} {v2} vizinhos.

ETI=['Fábrica em Guarulhos · atendemos {N}','Bordado e DTF · {N} e região','Krates · uniformes com a sua logo','Fábrica própria · prévia antes de produzir',
     'Pedido a partir de 3 peças · {N}','Guarulhos/SP · nota fiscal em todo pedido','Uniformes bordados · {cid}']

HSUB=['Mande a logo pelo WhatsApp e receba a prévia de como a sua logo fica na peça antes de produzir. Bordado a partir de 3 peças.',
      '{nome} com a logo da sua empresa, para quem está {em}. Você manda a logo, aprova a prévia e a gente produz.',
      'Atendemos {em} com {nomel} no bordado ou no DTF. Primeiro vem a prévia; só depois do seu ok entra em produção.',
      'Para empresas {em}: {nomel} com a sua marca, nota fiscal e pronta em até 5 dias úteis depois da prévia aprovada.',
      'Quer {nomel} com a sua logo {em}? Chame no WhatsApp, mande a arte e veja a prévia antes de fechar.',
      'Produção na nossa fábrica em Guarulhos, com entrega {em} ou retirada aqui: {nomel} com a sua marca, a partir de 3 peças no bordado.']

TEC=['<strong>Bordado, DTF e silk screen</strong> na mesma fábrica, com a sua marca em camiseta, polo, moletom e boné.',
     '<strong>Bordado computadorizado e estampa DTF</strong> feitos aqui: você fala direto com quem produz.',
     '<strong>Matriz de bordado feita na Krates</strong>, com bordadeira de 10 agulhas e conferência da prévia antes.',
     '<strong>Bordado para logo de empresa, DTF para arte colorida</strong>: a gente indica o que fica melhor na sua peça.']
TECS=['Bordado a partir de 3 peças · DTF e silk a partir de 5','Mínimo: 3 peças bordadas ou 5 estampadas','3 peças no bordado · 5 no DTF ou silk']

BTN=['Pedir orçamento no WhatsApp','Mandar a minha logo no WhatsApp','Quero ver a prévia','Chamar no WhatsApp agora','Fazer orçamento no WhatsApp']

STAT=[[('3','peças já é pedido'),('3','peças no bordado'),('3+','peças por pedido')],
      [('5 dias','úteis para ficar pronto'),('5 dias','úteis após a prévia'),('Até 5','dias úteis')],
      [('NF','em todo pedido'),('NF','no CNPJ da empresa'),('Prévia','antes de produzir')]]

CHIP1=['Prévia aprovada antes','Você aprova a arte antes','Prévia pelo WhatsApp']
CHIP2=[('10','Bordadeira 10 agulhas'),('NF','Nota fiscal'),('3','A partir de 3 peças')]

# seletor de quantidade
PKH=['Quantas peças <em>você precisa?</em>','Quantas peças <em>para a sua equipe?</em>','Comece pela <em>quantidade</em>','Escolha a quantidade <em>e já fale com a gente</em>']
PKP=['Toque e a conversa já abre com o seu pedido escrito.','Um toque e o WhatsApp abre com a mensagem pronta, já dizendo que você está {em}.',
     'Escolha uma faixa: a mensagem vai pronta e você só manda a logo depois.','Não precisa saber o número exato: escolha a faixa e a gente ajuda a fechar.']

# passos (manda a logo -> prévia -> aprova -> produz -> entrega/retira)
PSH=['Como pedir, <em>passo a passo</em>','Do WhatsApp à <em>peça pronta</em>','Seu pedido <em>em 5 passos</em>','Como funciona <em>o pedido</em>']
PS=[('Manda a logo',['Pelo WhatsApp, com a peça e a quantidade. Foto ou print da logo serve.','Diga a peça, quantas e para quando, e mande a logo em qualquer formato.',
                     'Pode ser PNG, PDF ou foto: a gente prepara a arte.','Chame no WhatsApp e mande a arte da sua marca, do jeito que você tiver.']),
    ('Recebe a prévia',['A gente monta a imagem de como a logo fica na peça.','Você vê a posição, o tamanho e as cores antes de qualquer peça ser feita.',
                        'Montamos a prévia com as cores da sua logo para você conferir.','Antes de produzir, chega no seu WhatsApp a prévia da peça com a logo.']),
    ('Aprova e paga o sinal',['Só começamos depois do seu ok, com um sinal.','Ajusta o que quiser; aprovou, paga o sinal e entra na fila.',
                              'Com a prévia aprovada, o sinal garante o início da produção.','Nada é produzido sem a sua aprovação.']),
    ('Produzimos',['Bordado ou estampa feitos na nossa fábrica em Guarulhos.','Em até 5 dias úteis depois da prévia aprovada.',
                   'A matriz do bordado é feita aqui e fica guardada para os próximos pedidos.','A peça sai da bordadeira já conferida com a prévia.']),
    ('Entrega ou retirada',['Retire na fábrica em Guarulhos ou receba {em}. O restante é pago na entrega.','O restante só é pago quando o pedido fica pronto.',
                            'Enviamos até você {em}, ou você retira aqui na fábrica.','Pronto, você paga o restante e recebe as peças com nota fiscal.'])]

# garantias (antes eram 3 cartões iguais em todas as páginas)
GAR=[[('Sinal e restante na entrega','Você paga um sinal para começar e o restante só quando o pedido está pronto.'),('Pagamento em duas partes','Sinal para iniciar e o restante na retirada ou quando o pedido sai para entrega.'),('Só paga tudo no fim','O restante do valor fica para quando as peças estão prontas; para começar, só o sinal.')],
     [('Ficou diferente, a gente refaz','Se a peça sair diferente da prévia aprovada, refazemos sem custo.'),('Fiel à prévia','O que você aprova na prévia é o que sai na peça. Se sair diferente, a gente refaz.'),('Refação sem custo','Peça diferente da prévia aprovada volta para a produção e é refeita sem custo para você.')],
     [('Empresa formal','Nota fiscal em todo pedido, emitida pela RVC VENDAS LTDA.'),('Com nota fiscal','A nota sai no CNPJ da sua empresa em todo pedido.'),('Empresa com CNPJ','A Krates é a RVC VENDAS LTDA, fábrica em Guarulhos, e todo pedido sai com nota.')]]
GARH=['Por que pedir <em>com a Krates</em>','Pedido <em>sem susto</em>','O que você <em>tem de garantia</em>']

# fotos reais da produção (img/site)
FOTOS=[('bordando-churras','Logo de restaurante sendo bordada na bordadeira da Krates'),('bordando-dxis','Logo de transportadora sendo bordada em camiseta escura'),
       ('bordando-golf','Bordado colorido de logo em andamento na máquina'),('patch-churras','Logo bordada pronta em camiseta preta'),
       ('opes-bordado','Camisetas e polos bordadas com logo de empresa'),('pedido-helston','Pedido com logo estampada embalado para entrega'),
       ('pedidos-embalados','Pedidos de uniforme embalados e prontos para retirada'),('camiseta-mega','Camiseta com logo bordada no peito'),
       ('bone-jesus','Boné sendo bordado com texto na frente')]
FTH=['Feito aqui, <em>na nossa fábrica</em>','Fotos reais <em>da produção</em>','Da bordadeira <em>para a sua equipe</em>']
FTP=['Fotos de pedidos produzidos na Krates, em Guarulhos.','Bordado e embalagem feitos por nós, sem terceirizar.','É assim que o seu pedido sai daqui: conferido com a prévia aprovada.']

# fechamento
FIMH=['Vamos vestir <em>o seu time?</em>','Pronto para <em>pedir?</em>','Mande a logo <em>e veja a prévia</em>','Sua marca <em>na peça certa</em>','Fale com <em>quem produz</em>']
FIMP=['Mande a logo da sua empresa e diga quantas peças. A gente monta a prévia para você ver como fica.',
      'Chame no WhatsApp com a logo e a quantidade de {nomel}: a prévia sai antes de qualquer produção.',
      'Atendemos {em} e região. Mande a arte, aprove a prévia e receba em até 5 dias úteis.',
      'É só mandar a logo pelo WhatsApp. Você vê a prévia e decide depois.',
      'Diga a peça, a cor e quantas unidades. A resposta vem com a prévia da sua logo.']
FX=['Pedir orçamento no WhatsApp','Mandar logo e ver a prévia','Orçamento de {nomel} no WhatsApp','Chamar a Krates no WhatsApp']

# FAQ local e geral (perguntas variadas; respostas só com fatos confirmados)
FQL=[('Vocês atendem {em}?',['Atendemos {em} e os bairros vizinhos, como {v1} e {v2}.','Atendemos, sim. Você combina tudo pelo WhatsApp e recebe {em} ou retira na fábrica.']),
     ('Entregam {em}?',['Sim. Enviamos o pedido até você {em}, ou você retira na nossa fábrica em Guarulhos.','Entregamos, sim, e se preferir também dá para retirar na fábrica em Guarulhos.']),
     ('Qual a distância de {N} até a Krates?',['{N} {dt}. Você pode retirar na fábrica ou receber no seu endereço.','{N} {dt}, então dá para combinar retirada ou envio.']),
     ('Preciso ir até a fábrica para pedir?',['Não precisa: logo, prévia e aprovação são feitas pelo WhatsApp, {em} mesmo.','Não precisa. Tudo é combinado pelo WhatsApp; você só escolhe se retira ou recebe.'])]
FQG=[('Qual o pedido mínimo?',['No bordado, a partir de 3 peças; na estampa DTF ou silk, a partir de 5.','3 peças bordadas ou 5 estampadas já fecham um pedido.','A partir de 3 peças no bordado e de 5 no DTF ou silk.']),
     ('Em quanto tempo fica pronto?',['Em até 5 dias úteis depois que você aprova a prévia.','O prazo é de até 5 dias úteis, contados da aprovação da prévia.','Até 5 dias úteis: o prazo começa quando você aprova a prévia.']),
     ('Vocês emitem nota fiscal?',['Sim, em todo pedido, no CNPJ da sua empresa.','Emitimos: todo pedido da Krates sai com nota fiscal.']),
     ('Como funciona o pagamento?',['Um sinal para começar e o restante na retirada ou quando o pedido sai para entrega.','Sinal na aprovação e o restante quando o pedido está pronto.','Você paga um sinal ao aprovar a prévia e acerta o restante quando as peças ficam prontas.']),
     ('Em que formato mando a logo?',['Qualquer um: PNG, PDF ou até foto. A gente prepara a arte.','Pode ser foto, print ou arquivo. A matriz do bordado é feita aqui.']),
     ('Dá para pôr o nome de cada pessoa?',['Sim. Mande a lista de nomes e a gente monta na prévia.','Dá. O nome vai bordado ou estampado em cada peça, conferido na prévia.'])]
