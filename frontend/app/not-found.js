import Link from "next/link";

export default function NaoEncontrado() {
    return (
        <div className="py-16 text-center">
            <h1 className="text-2xl font-bold text-blue-900">Página não encontrada</h1>
            <p className="mt-2 text-slate-600">
                O laboratorio ou a reserva que você procura não existe.
            </p>
            <Link
              href="/"
              className="mt-6 inline-block font-medium text-blue-700 hover:underline"
            >
                voltar para os laboratórios
            </Link>
        </div>
    );
}