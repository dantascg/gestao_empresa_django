from django.db import models
from django.conf import settings

# Create your models here.
class Pessoa(models.Model):
    # DADOS + PESSOAIS
    nome = models.CharField(max_length=100)
    cpf = models.CharField(max_length=11, unique=True)
    email = models.EmailField(max_length=150, unique=True)
    telefone = models.CharField(max_length=15)
    data_nascimento = models.DateField()
    rg = models.CharField(max_length=16, unique=True)

    criado_em = models.DateTimeField(auto_now_add=True) # preenchido na criação
    atualizado_em = models.DateTimeField(auto_now=True) # preenchido ao salvar

    usuario = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        unique=True
    )

    enderecos = models.ManyToManyField(
        'Endereco', 
        related_name='moradores',
        blank=True # Opcional, permite que uma Pessoa não tenha endereço
    )

    def __str__(self):
        return f"{self.nome} ({self.email})"

class Endereco(models.Model):
    rua = models.CharField(max_length=100)
    numero = models.CharField(max_length=8)
    bairro = models.CharField(max_length=50)
 
    cidade = models.CharField(max_length=100)
    estado = models.CharField(max_length=2)
    cep = models.CharField(max_length=9)

    def __str__(self):
        return f"{self.rua}, {self.numero} - {self.cidade}/{self.estado}"
    