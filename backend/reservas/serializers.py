from datetime import date
from rest_framework import serializers
from .models import Laboratorio, Reserva

class LaboratorioSerializer(serializers.ModelSerializer):
    class Meta:
        model = Laboratorio
        fields = ["id", "nome", "bloco", "capacidade"]

class ReservaSerializer(serializers.ModelSerializer):
    laboratorio_nome = serializers.CharField(
        source="laboratorio.nome", read_only=True
    )
    class Meta:
        model = Reserva
        fields = [
            "id",
            "laboratorio",
            "laboratorio_nome",
            "responsavel",
            "finalidade",
            "data",
            "hora_inicio",
            "hora_fim",
        ]

    def validate_data(self, valor):
        if valor < date.today():
            raise serializers.ValidationError(
                "Não é possível reservar em uma data passada."
            )
        return valor

    def validate(self, dados):
        instancia = self.instance
        laboratorio = dados.get(
            "laboratorio", getattr(instancia, "laboratorio", None)
        )
        data = dados.get("data", getattr(instancia, "data", None))
        inicio = dados.get("hora_inicio", getattr(instancia, "hora_inicio", None))
        fim = dados.get("hora_fim", getattr(instancia, "hora_fim", None))

        if inicio >= fim:
            raise serializers.ValidationError(
                {"hora_fim": "A hora de fim deve ser posterior à hora de início."}
            )

        conflitos = Reserva.objects.filter(
            laboratorio = laboratorio,
            data = data,
            hora_inicio__lt=fim,
            hora_fim__gt=inicio,
        )
        if instancia is not None:
            conflitos = conflitos.exclude(pk=instancia.pk)

        conflito = conflitos.first()
        if conflito:
            raise serializers.ValidationError(
                f"Conflito de horário: o laboratório já está reservado das "
                f"{conflito.hora_inicio:%H:%M} às {conflito.hora_fim:%H:%M} "
                f"para {conflito.responsavel}."
            )
        return dados