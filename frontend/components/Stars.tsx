export default function Stars({ value, count }: { value: number | null; count?: number }) {
  if (value === null) return <span>レビューなし</span>;
  const filled = Math.round(value);
  return (
    <span aria-label={`5点中${value.toFixed(1)}点`}>
      {"★".repeat(filled)}
      {"☆".repeat(5 - filled)} {value.toFixed(1)}
      {count !== undefined && ` (${count}件)`}
    </span>
  );
}
