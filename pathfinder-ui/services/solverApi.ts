export const solveGraph = async (payload: any) => {
    const res = await fetch(
        "https://pathsearch-production.up.railway.app/solve",
        {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify(payload)
        });
    return res.json();
};