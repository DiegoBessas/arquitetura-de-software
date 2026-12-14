#!/bin/bash
# Aula 001, exercício: desenhar a arquitetura inicial dos componentes de uma casa.
# Resolução de referência escrita pelo Claude (não é do aluno).
#
# Cada cômodo é um "componente" com nome, largura e lista de ligações (portas).
# O desenho é montado por funções, então para mudar a casa basta editar os dados.

# Desenha uma caixa com o nome centralizado: caixa "Nome" largura
caixa() {
    local nome="$1" largura="$2"
    local borda sobra esq dir
    borda="+$(printf '%*s' "$((largura - 2))" '' | tr ' ' '-')+"
    sobra=$((largura - 2 - ${#nome}))
    esq=$((sobra / 2))
    dir=$((sobra - esq))
    echo "$borda"
    printf '|%*s%s%*s|\n' "$esq" '' "$nome" "$dir" ''
    echo "$borda"
}

# Desenha duas caixas lado a lado: linha_de_comodos A B
linha_de_comodos() {
    paste -d' ' <(caixa "$1" 16) <(caixa "$2" 16)
}

echo "=============================================="
echo "   ARQUITETURA INICIAL DA CASA (componentes)"
echo "=============================================="
echo
echo "  [ Rua ]"
echo "     |"
caixa "Garagem" 20
echo "     |  (porta de ligação)"
caixa "Sala" 20
linha_de_comodos "Cozinha" "Banheiro"
linha_de_comodos "Quarto 1" "Quarto 2"
echo
echo "Componentes: Garagem, Sala, Cozinha, Banheiro, Quarto 1, Quarto 2"
echo "Ligações:    Rua-Garagem, Garagem-Sala, e a Sala se liga a Cozinha, Banheiro, Quarto 1 e Quarto 2"
