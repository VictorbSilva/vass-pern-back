from rest_framework import serializers
from vitrine.models import Produto, Categoria

class CategoriaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Categoria
        fields = ['id', 'nome', 'descricao', 'imagem']

# Enxuto de proposito, para o aninhamento dentro do produto. Com o serializer
# cheio, e sem paginacao (item #15), TODO produto do catalogo arrastaria junto a
# descricao e a URL da imagem da categoria dele.
class CategoriaResumoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Categoria
        fields = ['id', 'nome']

class ProdutoSerializer(serializers.ModelSerializer):
    categoria_resumo = CategoriaResumoSerializer(source='categoria', many=False, read_only=True)
    class Meta:
        model = Produto
        fields = ['id', 'nome', 'descricao', 'categoria', 'categoria_resumo', 'preco', 'imagem', 'ativo']
