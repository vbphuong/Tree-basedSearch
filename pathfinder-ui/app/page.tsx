"use client";

import { useState } from "react";
import { useGraph } from "@/hooks/useGraph";
import { useSearch } from "@/hooks/useSearch";
import GraphCanvas from "@/components/GraphCanvas";
import EdgeForm from "@/components/EdgeForm";

export default function Home() {
  const [step, setStep] = useState(1);

  const graph = useGraph(step);
  const search = useSearch();

  return (
    <div className="p-10 space-y-6">
      <h1 className="text-2xl font-bold">
        {step === 1 && "Step 1: Create Map"}
        {step === 2 && "Step 2: Select Origin & Destination"}
        {step === 3 && "Step 3: Choose Algorithm & Visualize"}
      </h1>

      {/* STEP 1 */}
      {step === 1 && graph.nodes.length > 0 && (
        <button
          onClick={() => setStep(2)}
          className="bg-black text-white px-4 py-2"
        >
          Confirm Map
        </button>
      )}

      {/* STEP 2 */}
      {step === 2 && (
        <div className="space-y-3">
          <div>Origin: {graph.origin ?? "None selected"}</div>
          <div>
            Destinations: {graph.destinations.join(", ") || "None"}
          </div>

          <div className="flex gap-2">
            <button
              onClick={() => {
                graph.setOrigin(null);
                graph.setDestinations([]);
              }}
              className="bg-gray-500 text-white px-3 py-1"
            >
              Reset
            </button>

            <button
              onClick={() => setStep(1)}
              className="bg-black text-white px-3 py-1"
            >
              Back
            </button>

            <button
              disabled={
                graph.origin === null ||
                graph.destinations.length === 0
              }
              onClick={() => setStep(3)}
              className="bg-green-600 text-white px-3 py-1"
            >
              Next
            </button>
          </div>
        </div>
      )}

      {/* STEP 3 */}
      {step === 3 && (
        <div className="space-y-3">
          <select
            value={search.method}
            onChange={(e) => search.setMethod(e.target.value)}
            className="border p-2"
          >
            <option value="bfs">BFS</option>
            <option value="dfs">DFS</option>
            <option value="dijk">Dijkstra</option>
            <option value="astar">A*</option>
            <option value="gbfs">Greedy</option>
            <option value="ida">IDA*</option>
            <option value="iddfs">IDDFS</option>
          </select>

          <div className="flex gap-2">
            <button
              onClick={() => setStep(2)}
              className="bg-gray-600 text-white px-3 py-1"
            >
              Back
            </button>

            <button
              onClick={() =>
                search.handleSolve(
                  graph.nodes,
                  graph.edges,
                  graph.origin,
                  graph.destinations
                )
              }
              className="bg-red-600 text-white px-3 py-1"
            >
              Solve
            </button>
          </div>

          {search.resultCost !== null && (
            <div className="text-sm">
              Cost: {search.resultCost} | Expanded:{" "}
              {search.expanded}
            </div>
          )}
        </div>
      )}

      {/* EDGE FORM */}
      {graph.showEdgeForm && <EdgeForm {...graph} />}

      {/* CANVAS */}
      <GraphCanvas
        {...graph}
        resultPath={search.resultPath}
        step={step}
      />
    </div>
  );
}