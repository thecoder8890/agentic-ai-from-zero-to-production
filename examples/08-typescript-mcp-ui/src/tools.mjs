export const TOOL_DEFINITIONS = [
  {
    name: "estimate_vram",
    description: "Estimate GPU VRAM (GB) for quantized open-weight LLM inference.",
    inputSchema: {
      paramsBillions: "number (>0)",
      quantBits: "4 | 8 | 16",
      contextTokens: "number (default 8192)"
    }
  },
  {
    name: "check_license_risk",
    description: "Classify an upstream license string into OSI permissive, copyleft, source-available, or open-weight.",
    inputSchema: {
      license: "string"
    }
  }
];

export function runTool(name, args = {}) {
  if (name === "estimate_vram") {
    const params = Number(args.paramsBillions);
    const bits = Number(args.quantBits || 4);
    const ctx = Number(args.contextTokens || 8192);
    if (!Number.isFinite(params) || params <= 0) {
      throw new Error("paramsBillions must be a positive number");
    }
    if (![4, 8, 16].includes(bits)) {
      throw new Error("quantBits must be 4, 8, or 16");
    }
    const weightsGb = (params * bits) / 8;
    const kvAndOverheadGb = Math.max(1.2, (ctx / 8192) * params * 0.08 + 1.0);
    const totalGb = Number((weightsGb + kvAndOverheadGb).toFixed(2));
    return {
      paramsBillions: params,
      quantBits: bits,
      contextTokens: ctx,
      weightsGb: Number(weightsGb.toFixed(2)),
      kvAndOverheadGb: Number(kvAndOverheadGb.toFixed(2)),
      estimatedTotalVramGb: totalGb
    };
  }

  if (name === "check_license_risk") {
    const raw = String(args.license || "").trim();
    const lower = raw.toLowerCase();
    let category = "uncertain";
    let osiApproved = false;
    if (["mit", "apache-2.0", "bsd-2-clause", "bsd-3-clause", "postgresql"].some((k) => lower.includes(k))) {
      category = "osi-permissive";
      osiApproved = true;
    } else if (["agpl", "gpl", "lgpl"].some((k) => lower.includes(k))) {
      category = "osi-copyleft";
      osiApproved = true;
    } else if (["elastic", "elv2", "busl", "bsl", "sustainable use", "rsal", "sspl", "open webui"].some((k) => lower.includes(k))) {
      category = "source-available";
    } else if (["llama", "gemma", "openrail", "cc-by-nc"].some((k) => lower.includes(k))) {
      category = "open-weight-custom";
    }
    return { license: raw, category, osiApproved };
  }

  throw new Error(`Unknown tool: ${name}`);
}
