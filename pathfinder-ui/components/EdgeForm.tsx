"use client";

type Props = {
    tempFrom: number | null;
    tempTo: number | null;
    tempCost: number;
    tempOneWay: boolean;
    setTempCost: (v: number) => void;
    setTempOneWay: (v: boolean) => void;
    createEdge: () => void;
};

export default function EdgeForm({
    tempFrom,
    tempTo,
    tempCost,
    tempOneWay,
    setTempCost,
    setTempOneWay,
    createEdge,
}: Props) {
    return (
        <div className="border p-4 bg-gray-100 space-y-2 w-60">
            <div>
                Edge: {tempFrom} → {tempTo}
            </div>

            <input
                type="number"
                value={tempCost}
                className="border p-1 w-full"
                onChange={(e) => setTempCost(Number(e.target.value))}
            />

            <select
                className="border p-1 w-full"
                value={tempOneWay ? "true" : "false"}
                onChange={(e) => setTempOneWay(e.target.value === "true")}
            >
                <option value="false">Two Way</option>
                <option value="true">One Way</option>
            </select>

            <button
                onClick={createEdge}
                className="bg-black text-white px-3 py-1 w-full"
            >
                Create Edge
            </button>
        </div>
    );
}