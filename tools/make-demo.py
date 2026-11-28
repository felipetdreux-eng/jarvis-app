import re,json,sys
src=sys.argv[1]; out=sys.argv[2]
s=open(src,encoding="utf-8").read()
D=json.loads(re.search(r'<script id="data" type="application/json">(.*?)</script>',s,re.S).group(1))
sk=[x for x in D['skills'] if x.get('src') in('anthropic','anthropic-example')]
def N(id,folder,links,body,status=""):
    return {"id":id,"folder":folder,"status":status,"links":links,"ex":"","body":body,"size":len(body)}
notes=[
 N("Comece aqui","Sobre mim",["Meus projetos","Estudos","Ideias","Rotina"],"## Bem-vindo ao Jarvis\n- Cada ponto é uma nota. As linhas são os links entre elas\n- Botão **modelo** (tecla G) troca entre galáxia, plano e esfera\n- Busque notas e skills na barra de cima\n- Quer usar suas notas do Obsidian? Peça pra quem te mandou o app ligar o seu vault"),
 N("Quem sou eu","Sobre mim",["Comece aqui","Metas"],"- Escreva aqui quem você é e o que quer\n- Ex.: o que estuda, onde trabalha, o que quer conquistar"),
 N("Metas","Sobre mim",["Quem sou eu","Meus projetos"],"- Meta do mês\n- Meta de 6 meses\n- O que te impede"),
 N("Rotina","Pessoal",["Comece aqui","Estudos"],"- Onde você está em cada dia\n- Horários livres pra projetos"),
 N("Interesses","Pessoal",["Quem sou eu"],"- Hobbies, séries, música, esportes"),
 N("Meus projetos","Projetos",["Projeto exemplo A","Projeto exemplo B","Metas"],"- Lista dos projetos ativos, parados e ideias futuras"),
 N("Projeto exemplo A","Projetos",["Meus projetos","Tarefas A","Decisões A"],"- Objetivo do projeto\n- Estado atual\n- Próximo passo","ativa"),
 N("Tarefas A","Projetos",["Projeto exemplo A"],"- [ ] Primeira tarefa\n- [ ] Segunda tarefa"),
 N("Decisões A","Projetos",["Projeto exemplo A"],"- Data: o que foi decidido e por quê"),
 N("Projeto exemplo B","Projetos",["Meus projetos","Pesquisa B"],"- Objetivo\n- Estado","em espera"),
 N("Pesquisa B","Projetos",["Projeto exemplo B","Ideias"],"- Links e achados"),
 N("Estudos","Estudos",["Matemática","Idiomas","Rotina"],"- Como você estuda\n- Metas de estudo por dia"),
 N("Matemática","Estudos",["Estudos","Frações","Equações","Regra de três"],"- Assuntos da matéria e o que já dominou"),
 N("Frações","Estudos",["Matemática"],"- Regra, exemplo resolvido, exercícios"),
 N("Equações","Estudos",["Matemática"],"- Regra, exemplo resolvido, exercícios"),
 N("Regra de três","Estudos",["Matemática"],"- Regra, exemplo resolvido, exercícios"),
 N("Idiomas","Estudos",["Estudos"],"- Vocabulário e metas"),
 N("Ideias","Ideias",["Ideia 1","Ideia 2","Ideia 3","Meus projetos"],"- Solte aqui tudo que vier à cabeça. Revise no fim da semana"),
 N("Ideia 1","Ideias",["Ideias"],"- Descreva em uma linha"),
 N("Ideia 2","Ideias",["Ideias"],"- Descreva em uma linha"),
 N("Ideia 3","Ideias",["Ideias","Projeto exemplo B"],"- Descreva em uma linha"),
 N("Pessoas","Pessoas",["Amigo 1","Amigo 2"],"- Quem importa pra você e o que fazem juntos"),
 N("Amigo 1","Pessoas",["Pessoas"],"- Como se conheceram, o que gosta"),
 N("Amigo 2","Pessoas",["Pessoas"],"- Como se conheceram, o que gosta"),
 N("Ferramentas","IA e ferramentas",["Claude","Gemini","Obsidian"],"- Apps e IAs que você usa e pra quê"),
 N("Claude","IA e ferramentas",["Ferramentas"],"- Como você usa"),
 N("Gemini","IA e ferramentas",["Ferramentas"],"- Chave grátis do Google AI Studio vale pro chat do Jarvis"),
 N("Obsidian","IA e ferramentas",["Ferramentas","Comece aqui"],"- Suas notas em arquivos .md numa pasta (vault)"),
]
# notas extras pra encher a galaxia
for i in range(1,19):
    notes.append(N("Nota %d"%i,["Ideias","Projetos","Estudos","Pessoal"][i%4],["Comece aqui"] if i%5==0 else [notes[(i*3)%len(notes)]["id"]],"- Exemplo. Apague e escreva a sua"))
ids={n['id'] for n in notes}
for n in notes: n['links']=[l for l in n['links'] if l in ids]
D2={"skills":sk,"notes":notes}
data=json.dumps(D2,ensure_ascii=False)
s=re.sub(r'(<script id="data" type="application/json">).*?(</script>)',lambda m:m.group(1)+data.replace('</','<\\/')+m.group(2),s,count=1,flags=re.S)
# projetos genericos
a=s.index("var P=["); b=s.index("],o=document.getElementById('prj')")
s=s[:a]+'var P=[{"nome":"Estudar","urls":["https://claude.ai","https://www.youtube.com"]},{"nome":"Trabalho","urls":["https://mail.google.com","https://drive.google.com"]}'+s[b:]
s=s.replace('<button class="btn" id="tpl"','<button class="btn" id="vb" aria-label="Escolher pasta do Obsidian" onclick="console.log(\'__JARVIS__vault\')">meu Obsidian</button>\n    <button class="btn" id="tpl"',1)
s=s.replace("Você é o Jarvis do Felipe.","Você é o Jarvis, assistente pessoal do usuário.")
s=s.replace("Onde ele está hoje: '+where(now)+'.","")
a=s.index("function where(d){"); b=s.index("\n",s.index("return casa('pai')}",a))
s=s[:a]+"function where(d){return 'hoje'}"+s[b:]
s=s.replace("'Agenda24':'#ff5fa2',","'Estudos':'#ff5fa2','Ideias':'#ffd36b',")
open(out,"w",encoding="utf-8").write(s)
print(len(notes),len(sk))
