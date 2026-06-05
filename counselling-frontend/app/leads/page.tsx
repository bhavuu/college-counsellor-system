async function getLeads() {
  const response = await fetch(
    "http://127.0.0.1:8000/api/leads/"
  );

  return response.json();
}

export default async function LeadsPage() {
  const leads = await getLeads();

  return (
    <div>
      <h1>Leads</h1>

      {leads.map((lead: any) => (
        <div key={lead.id}>
          {lead.name}
        </div>
      ))}
    </div>
  );
}