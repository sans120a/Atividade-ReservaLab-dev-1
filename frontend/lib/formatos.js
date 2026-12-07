export function formatarData(dataIso) {
    return new Date(`${dataIso}T00:00:00`).toLocaleDateString("pt-BR", {
        weekday: "long",
        day: "2-digit",
        month: "long",
    });
}

export function formatarHora(hora) {
    return hora?.slice(0, 5) ?? "";
}