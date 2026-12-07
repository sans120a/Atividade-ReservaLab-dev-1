const API_URL = process.env.API_URL ?? "http://127.0.0.1:8000/api";

async function requisitar(caminho) {
    const resposta = await fetch(`${API_URL}${caminho}`);

    if (resposta.status === 404) return null;
    if (!resposta.ok) {
        throw new Error(`A API respondeu ${resposta.status} ao acessar ${caminho}`);
    }
    return resposta.json();
}

export function listarLaboratorios() {
    return requisitar("/laboratorios/");
}

export function buscarLaboratorio(id) {
    return requisitar(`/laboratorios/${id}/`);
}

export function listarReservas({ laboratorio, data } = {}) {
    const filtros = new URLSearchParams();
    if (laboratorio) filtros.set("laboratorio", laboratorio);
    if (data) filtros.set("data", data);
    return requisitar(`/reservas/?${filtros}`);
}

export function buscarReserva(id) {
    return requisitar(`/reservas/${id}`)
}