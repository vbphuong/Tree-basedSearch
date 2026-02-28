export default function GridLayer({ gridSize, cellSize, canvasSize }: any) {
    return (
        <>
            {Array.from({ length: gridSize + 1 }).map((_, i) => (
                <line key={"v" + i}
                    x1={i * cellSize} y1={0}
                    x2={i * cellSize} y2={canvasSize}
                    stroke="#eee" />
            ))}
            {Array.from({ length: gridSize + 1 }).map((_, i) => (
                <line key={"h" + i}
                    x1={0} y1={i * cellSize}
                    x2={canvasSize} y2={i * cellSize}
                    stroke="#eee" />
            ))}
        </>
    )
}