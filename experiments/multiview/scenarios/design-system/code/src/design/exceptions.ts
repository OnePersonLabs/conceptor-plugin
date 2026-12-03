export type DesignException = {
  component: string;
  property: 'color' | 'font' | 'padding';
  value: string;
  reason: string;
  owner: string;
};

export const exceptions: DesignException[] = [];

export function exceptionFor(component: string, property: DesignException['property']) {
  return exceptions.find((e) => e.component === component && e.property === property)?.value;
}
