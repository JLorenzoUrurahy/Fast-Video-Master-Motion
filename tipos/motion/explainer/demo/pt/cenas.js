// Demonstracao do modo explainer: uma cena de cada tipo, com dados inventados (por isso "ilustrativo").
// Num video de verdade os textos vem do textos.js aprovado (chave "bloco.N") e os tempos `t` e `q` vem do words.json.
window.DUR = 43;
window.CENAS = [
  { t: 0, tipo: 'frase', chip: 'gancho.1', linhas: ['gancho.2', 'gancho.3', 'gancho.4'], destaque: 3 },
  { t: 3, tipo: 'contador', chip: 'Contador', de: 0, ate: 12480, rotulo: 'pedidos em um mês', sub: 'contra 4.100 no mês anterior', fonte: 'Fonte: dados ilustrativos' },
  { t: 6.5, tipo: 'cartoes', titulo: 'Quatro frentes', itens: [{ n: '48%', t: 'Abertura de e-mail' }, { n: '3,2x', t: 'Retorno do anúncio' }, { n: '17', t: 'Clientes novos' }, { n: '9 dias', t: 'Do contato ao contrato' }] },
  { t: 10, tipo: 'antes_depois', chip: 'Antes e depois', antes: { rot: '2023', n: '6 horas', t: 'para liberar um voo' }, depois: { rot: '2026', n: '15 minutos', t: 'com o cadastro digital' } },
  { t: 13.5, tipo: 'versus', a: { rot: 'Mito', t: 'Carro blindado é o que protege o executivo' }, b: { rot: 'Fato', t: 'O que protege é a rota planejada antes de sair' }, risca: true, selo: { txt: 'Mito derrubado', cor: 'cor2', q: 16, y: 1322 } },
  { t: 17, tipo: 'destaque', titulo: 'Olhe o canto do céu', img: 'cidade.jpg', alvo: [.71, .23, .09], rotulo: 'Drone a 120 m' },
  { t: 20.5, tipo: 'foto', img: 'cidade.jpg', revela: 'ripas', chip: 'Foto de banco', legenda: 'Uma imagem em tela cheia com legenda', credito: 'Imagem: demonstração', mov: [1.02, 1.16, .62, .35] },
  { t: 24, tipo: 'grade', titulo: 'Todos iguais. Menos um.', n: 12, rotulo: 'igual', fora: 8, rotulo_fora: 'este' },
  { t: 27.5, tipo: 'grafico', titulo: 'Alcance na semana', forma: 'barras-linha', ilustrativo: true, destaque: 6, dados: [{ r: 'Seg', v: 31 }, { r: 'Ter', v: 44 }, { r: 'Qua', v: 38 }, { r: 'Qui', v: 61 }, { r: 'Sex', v: 70 }, { r: 'Sáb', v: 92 }] },
  { t: 31.5, tipo: 'lista', titulo: 'Três passos', itens: [{ t: 'Cadastre a aeronave' }, { t: 'Peça a autorização do voo' }, { t: 'Confira o espaço aéreo', ic: 'ok' }, { t: 'Decolar sem conferir', ic: 'x' }] },
  { t: 34.5, tipo: 'linha_tempo', chip: 'Linha do tempo', pontos: [{ d: '1945', t: 'Três líderes dividem o mapa' }, { d: '1991', t: 'O mapa muda de novo' }, { d: '2026', t: 'Outra mesa, outros três' }] },
  { t: 37.5, tipo: 'fluxo', titulo: 'Um conteúdo, três canais', origem: 'Roteiro', meios: ['Reels', 'Shorts', 'TikTok'], destino: 'Alcance' },
  { t: 40.5, tipo: 'citacao', texto: 'Bloquear um drone é como gritar mais alto que o controle remoto dele.', grifo: 'gritar mais alto', autor: '@joaoururahy' },
];
