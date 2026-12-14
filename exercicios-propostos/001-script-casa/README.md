# Aula 001: script da casa

Exercício proposto no slide 38 da [aula 001](../../slides/001-apresentacao-da-disciplina.pdf): escrever um
script (shell ou PowerShell) que desenhe a arquitetura inicial dos componentes de uma casa. Os slides 39 e 40 trazem um
exemplo curto em PowerShell e outro em shell.

> `esquema_arquitetura_casa.sh` foi **escrito pelo Claude**, não é do aluno. Serve de comparação.

Em vez de repetir comandos `echo`, o script trata cada cômodo como um componente com nome, desenhado por
funções (`caixa` e `linha_de_comodos`). Trocar a casa é só mudar as chamadas no fim do arquivo. Verificado:
`bash -n` (sintaxe) sem erros e execução com a saída esperada.

```bash
chmod +x esquema_arquitetura_casa.sh
./esquema_arquitetura_casa.sh
```

Não há versão em PowerShell, porque não tenho como testá-la aqui.
