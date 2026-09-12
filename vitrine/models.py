from django.db import models

from vitrine.imagens import converter_para_webp

# Create your models here.

class Categoria(models.Model):
    nome = models.CharField(max_length=200)
    descricao = models.TextField(blank=True, null=True)

    # Sem `save()` proprio: o unico motivo dele existir era converter a imagem
    # da categoria, e o card passou a usar icone. O `converter_para_webp` segue
    # vivo — quem usa e o Produto, logo abaixo.

    class Meta:
        ordering = ['nome']

    def __str__(self):
        return self.nome


class Produto(models.Model):
    nome = models.CharField(max_length=200)
    categoria = models.ForeignKey(Categoria, null=True, on_delete=models.PROTECT, related_name='produtos')
    descricao = models.TextField(null=True, blank=True)
    preco = models.DecimalField(max_digits=10, decimal_places=2)
    imagem = models.ImageField(upload_to='produtos', null=True, blank=True)
    ativo = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['nome']

    def save(self, *args, **kwargs):
        if self.imagem and not self.imagem._committed:
            self.imagem = converter_para_webp(self.imagem)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.nome

