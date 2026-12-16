import { useEffect, useMemo, useState } from "react";
import { LayoutDashboard, Apple, Package, ShoppingCart, TrendingUp, AlertTriangle, RefreshCw, Leaf, Menu, X, Eye, EyeOff, LogOut } from "lucide-react";
import { ResponsiveContainer, BarChart, Bar, XAxis, YAxis, Tooltip, CartesianGrid, PieChart, Pie, Cell } from "recharts";
import api from "./api";

const nav = [
  ["Dashboard", LayoutDashboard], ["Fruits", Apple], ["Inventory", Package],
  ["Purchases", ShoppingCart], ["Sales", TrendingUp], ["Spoilage", AlertTriangle],
  ["Analytics", TrendingUp], ["Restocking", RefreshCw]
];
const today = () => new Date().toISOString().slice(0, 10);
const money = n => `₹${Number(n || 0).toLocaleString("en-IN", { maximumFractionDigits: 2 })}`;
const qty = n => Number(n || 0).toLocaleString("en-IN", { maximumFractionDigits: 2 });

export default function App() {
  const [isLoggedIn, setIsLoggedIn] = useState(false);
  const [loginEmail, setLoginEmail] = useState("");
  const [loginPassword, setLoginPassword] = useState("");
  const [showPassword, setShowPassword] = useState(false);
  const [loginError, setLoginError] = useState("");
  const [page, setPage] = useState("Dashboard");
  const [mobileOpen, setMobileOpen] = useState(false);
  const [refreshKey, setRefreshKey] = useState(0);
  const [toast, setToast] = useState("");
  const [error, setError] = useState("");
  const [busy, setBusy] = useState(false);
  const [dashboard, setDashboard] = useState({});
  const [fruits, setFruits] = useState([]);
  const [settings, setSettings] = useState([]);
  const [inventory, setInventory] = useState([]);
  const [purchases, setPurchases] = useState([]);
  const [sales, setSales] = useState([]);
  const [spoilage, setSpoilage] = useState([]);
  const [weekly, setWeekly] = useState({ daily: [], top_fruits: [] });
  const [predictions, setPredictions] = useState([]);
  const [restocking, setRestocking] = useState([]);

  const reload = () => setRefreshKey(x => x + 1);
  const handleDemoLogin = (event) => {
    event.preventDefault();
    if (!loginEmail.trim() || !loginPassword.trim()) {
      setLoginError("Please enter both email and password.");
      return;
    }
    setLoginError("");
    setIsLoggedIn(true);
  };
  const notify = msg => { setToast(msg); setTimeout(() => setToast(""), 3500); };
  const request = async fn => {
    setBusy(true); setError("");
    try { await fn(); reload(); }
    catch (e) { const msg = e.response?.data?.detail || e.message || "Something went wrong"; setError(msg); }
    finally { setBusy(false); }
  };

  // Keep this Hook unconditional so React sees the same Hook order on every render.
  // Fetch dashboard data only after the demo user has signed in.
  useEffect(() => {
    if (!isLoggedIn) return undefined;

    let active = true;
    Promise.allSettled([
      api.get("/dashboard"), api.get("/fruits"), api.get("/vendor-fruits"),
      api.get("/inventory"), api.get("/purchases"), api.get("/sales"),
      api.get("/spoilage"), api.get("/analytics/weekly"), api.get("/predictions"),
      api.get("/restocking")
    ]).then(results => {
      if (!active) return;
      const setters = [setDashboard, setFruits, setSettings, setInventory, setPurchases, setSales, setSpoilage, setWeekly, setPredictions, setRestocking];
      results.forEach((r, i) => { if (r.status === "fulfilled") setters[i](r.value.data); });
    });
    return () => { active = false; };
  }, [refreshKey, isLoggedIn]);

  if (!isLoggedIn) return <LoginPage
    email={loginEmail} setEmail={setLoginEmail}
    password={loginPassword} setPassword={setLoginPassword}
    showPassword={showPassword} setShowPassword={setShowPassword}
    error={loginError} onSubmit={handleDemoLogin}
  />;

  const shellPage = p => { setPage(p); setMobileOpen(false); setError(""); };
  return <div className="app-shell">
    <aside className={`sidebar ${mobileOpen ? "open" : ""}`}>
      <div className="brand"><div className="brand-mark"><Leaf size={22}/></div><div><b>FruitSense</b><small>Fresh stock. Smart decisions.</small></div><button className="mobile-close" onClick={() => setMobileOpen(false)}><X/></button></div>
      <div className="nav-label">WORKSPACE</div>
      {nav.map(([name, Icon]) => <button key={name} className={`nav-item ${page === name ? "active" : ""}`} onClick={() => shellPage(name)}><Icon size={18}/><span>{name}</span>{name === "Restocking" && restocking.filter(x => x.needs_restock).length > 0 && <i>{restocking.filter(x => x.needs_restock).length}</i>}</button>)}
      <div className="sidebar-bottom"><div className="status-dot"/> Demo vendor workspace <small>FruitSense v1.0</small></div>
    </aside>
    {mobileOpen && <div className="scrim" onClick={() => setMobileOpen(false)}/>}
    <main className="main">
      <header className="topbar"><button className="mobile-menu" onClick={() => setMobileOpen(true)}><Menu/></button><div><span className="eyebrow">INVENTORY INTELLIGENCE</span><h1>{page}</h1></div><div className="top-actions"><span className="live"><i/> System online</span><button className="icon-button" onClick={reload} title="Refresh"><RefreshCw size={17}/></button><button className="logout-button" onClick={() => { setIsLoggedIn(false); setLoginPassword(""); }} title="Log out"><LogOut size={15}/><span>Logout</span></button><div className="avatar">DV</div></div></header>
      <div className="content">
        {error && <div className="alert error"><AlertTriangle size={17}/>{error}<button onClick={() => setError("")}>×</button></div>}
        {toast && <div className="alert success">{toast}</div>}
        {busy && <div className="loading-line"/>}
        {page === "Dashboard" && <Dashboard data={dashboard} weekly={weekly} inventory={inventory} restocking={restocking} setPage={shellPage}/>}
        {page === "Fruits" && <Fruits fruits={fruits} settings={settings} request={request} notify={notify}/>}
        {page === "Inventory" && <Inventory rows={inventory}/>}
        {page === "Purchases" && <Purchases fruits={fruits} rows={purchases} request={request}/>}
        {page === "Sales" && <Sales fruits={fruits} rows={sales} request={request}/>}
        {page === "Spoilage" && <Spoilage rows={spoilage} inventory={inventory} request={request}/>}
        {page === "Analytics" && <Analytics weekly={weekly} predictions={predictions}/>}
        {page === "Restocking" && <Restocking rows={restocking}/>}
      </div>
      <footer>FruitSense <span>•</span> Inventory and demand intelligence for smarter fruit retail</footer>
    </main>
  </div>;
}


function LoginPage({ email, setEmail, password, setPassword, showPassword, setShowPassword, error, onSubmit }) {
  return <div className="login-page">
    <div className="login-visual">
      <div className="login-brand"><div className="login-brand-mark"><Leaf size={25}/></div><span>FruitSense</span></div>
      <div className="login-message"><span className="login-kicker">SMART FRUIT RETAIL MANAGEMENT</span><h1>Fresh stock.<br/>Smart decisions.</h1><p>Manage your fruit inventory, track sales and make better stocking decisions — all in one place.</p><div className="login-fruit-art">🍎 🍊 🍇 🍋</div></div>
      <small className="login-copyright">FruitSense · Inventory intelligence</small>
    </div>
    <div className="login-panel-wrap"><form className="login-card" onSubmit={onSubmit}>
      <div className="login-mobile-brand"><div className="login-brand-mark"><Leaf size={22}/></div><b>FruitSense</b></div>
      <span className="login-kicker">MANAGER WORKSPACE</span><h2>Welcome back</h2><p className="login-subtitle">Sign in to continue to your dashboard.</p>
      <label htmlFor="login-email">Email address</label><input id="login-email" type="email" placeholder="manager@fruitsense.com" value={email} onChange={e => setEmail(e.target.value)} autoComplete="username" required/>
      <label htmlFor="login-password">Password</label><div className="password-field"><input id="login-password" type={showPassword ? "text" : "password"} placeholder="Enter your password" value={password} onChange={e => setPassword(e.target.value)} autoComplete="current-password" required/><button type="button" onClick={() => setShowPassword(v => !v)} aria-label={showPassword ? "Hide password" : "Show password"}>{showPassword ? <EyeOff size={17}/> : <Eye size={17}/>}</button></div>
      {error && <div className="login-error">{error}</div>}
      <button className="login-submit" type="submit">Sign in <span>→</span></button>
      <div className="demo-note"><b>Demo access</b><span>Enter any valid email address and any password to open the demonstration dashboard.</span></div>
    </form></div>
  </div>;
}

function PageIntro({title, subtitle, action}) { return <div className="page-intro"><div><h2>{title}</h2><p>{subtitle}</p></div>{action}</div>; }
function Stat({label, value, note, icon: Icon, tone="green"}) { return <div className="stat-card"><div className={`stat-icon ${tone}`}><Icon size={19}/></div><div className="stat-label">{label}</div><div className="stat-value">{value}</div><div className="stat-note">{note}</div></div>; }
function Empty({text="No records yet."}) { return <div className="empty">{text}</div>; }
function Table({columns, rows, empty}) { return <div className="table-wrap"><table><thead><tr>{columns.map(c=><th key={c.label}>{c.label}</th>)}</tr></thead><tbody>{rows.length ? rows.map((r,i)=><tr key={r.id ?? i}>{columns.map(c=><td key={c.label}>{c.render ? c.render(r) : r[c.key]}</td>)}</tr>) : <tr><td colSpan={columns.length}><Empty text={empty}/></td></tr>}</tbody></table></div>; }
function Panel({title, subtitle, children, action}) { return <section className="panel"><div className="panel-head"><div><h3>{title}</h3>{subtitle && <p>{subtitle}</p>}</div>{action}</div>{children}</section>; }

function Dashboard({ data, weekly, inventory, restocking, setPage }) {
  const low = restocking.filter((item) => item.needs_restock).length;

  const restockColumns = [
    { label: "Fruit", key: "fruit_name" },
    {
      label: "Current stock",
      render: (row) => `${qty(row.current_stock)} kg`,
    },
    {
      label: "7-day forecast",
      render: (row) => `${qty(row.forecast_quantity)} kg`,
    },
    {
      label: "Suggested order",
      render: (row) => (
        <b className={row.needs_restock ? "text-orange" : "text-green"}>
          {qty(row.suggested_quantity)} kg
        </b>
      ),
    },
    {
      label: "Status",
      render: (row) => (
        <span className={`pill ${row.needs_restock ? "warning" : "good"}`}>
          {row.needs_restock ? "Restock" : "On track"}
        </span>
      ),
    },
  ];

  return (
    <>
      <div className="welcome">
        <div>
          <span className="eyebrow light">YOUR DAILY OVERVIEW</span>
          <h2>Good business starts with fresh data.</h2>
          <p>Track stock, monitor sales and plan your next purchase with confidence.</p>
        </div>
        <div className="welcome-art">
          <span>🍊</span><span>🍎</span><span>🥭</span><span>🍇</span>
        </div>
      </div>

      <div className="stats-grid">
        <Stat label="Total available stock" value={`${qty(data.total_stock)} kg`} note="Across all active batches" icon={Package} />
        <Stat label="Today's revenue" value={money(data.today_revenue)} note={`${qty(data.today_quantity_sold)} kg sold today`} icon={TrendingUp} tone="blue" />
        <Stat label="Fruit varieties" value={data.fruit_types ?? 0} note="Configured in fruit master" icon={Apple} tone="orange" />
        <Stat label="Restock alerts" value={low} note="Items below stock target" icon={AlertTriangle} tone="purple" />
      </div>

      <div className="dashboard-grid">
        <Panel title="Sales performance" subtitle="Daily quantity sold over the last 7 days">
          <div className="chart">
            <ResponsiveContainer width="100%" height="100%">
              <BarChart data={weekly.daily}>
                <CartesianGrid strokeDasharray="3 3" vertical={false} stroke="#edf1ee" />
                <XAxis dataKey="date" tickFormatter={(value) => new Date(value + "T00:00:00").toLocaleDateString("en-IN", { weekday: "short" })} axisLine={false} tickLine={false} />
                <YAxis axisLine={false} tickLine={false} />
                <Tooltip />
                <Bar dataKey="quantity" name="Quantity (kg)" fill="#23966a" radius={[6, 6, 0, 0]} />
              </BarChart>
            </ResponsiveContainer>
          </div>
        </Panel>

        <Panel title="Stock health" subtitle="Quick inventory snapshot">
          <div className="stock-summary">
            <div className="stock-ring"><div><b>{inventory.length}</b><small>fruit types</small></div></div>
            <div className="stock-legend">
              <div><i className="dot green-dot" />Tracked fruit types <b>{inventory.length}</b></div>
              <div><i className="dot orange-dot" />Batches expiring soon <b>{data.batches_expiring_soon ?? 0}</b></div>
              <div><i className="dot purple-dot" />Restock suggestions <b>{low}</b></div>
            </div>
          </div>
          <button className="text-link" onClick={() => setPage("Inventory")}>View inventory →</button>
        </Panel>
      </div>

      <Panel
        title="Restocking priorities"
        subtitle="Based on recent sales velocity, lead time and safety stock"
        action={<button className="text-link" onClick={() => setPage("Restocking")}>View all →</button>}
      >
        <Table
          columns={restockColumns}
          rows={restocking.slice(0, 5)}
          empty="No restocking data available."
        />
      </Panel>
    </>
  );
}

function Fruits({fruits, settings, request, notify}) {
  const [form,setForm]=useState({name:"",default_spoilage_days:5,unit:"kg"});
  const [editing,setEditing]=useState(null);
  const [config,setConfig]=useState({});
  useEffect(()=>{ const next={}; settings.forEach(s=>next[s.id]={spoilage_days:s.spoilage_days,safety_stock:s.safety_stock,lead_time_days:s.lead_time_days,target_stock:s.target_stock,is_active:s.is_active}); setConfig(next); },[settings]);
  const saveFruit=e=>{e.preventDefault();request(async()=>{await api.post("/fruits",{...form,default_spoilage_days:Number(form.default_spoilage_days)});setForm({name:"",default_spoilage_days:5,unit:"kg"});notify("Fruit added successfully.");});};
  const saveSettings=id=>request(async()=>{await api.put(`/vendor-fruits/${id}`,{...config[id],spoilage_days:Number(config[id].spoilage_days),safety_stock:Number(config[id].safety_stock),lead_time_days:Number(config[id].lead_time_days),target_stock:Number(config[id].target_stock)});setEditing(null);notify("Fruit settings updated.");});
  return <>
    <PageIntro title="Fruit master" subtitle="Manage fruit varieties and configure how each item is stocked."/>
    <div className="split-grid">
      <Panel title="Add a fruit" subtitle="Create a new item in your catalogue"><form className="form-grid" onSubmit={saveFruit}><label>Fruit name<input required value={form.name} onChange={e=>setForm({...form,name:e.target.value})} placeholder="e.g. Dragon fruit"/></label><label>Default shelf life (days)<input type="number" min="1" required value={form.default_spoilage_days} onChange={e=>setForm({...form,default_spoilage_days:e.target.value})}/></label><label>Unit<select value={form.unit} onChange={e=>setForm({...form,unit:e.target.value})}><option value="kg">Kilogram (kg)</option><option value="piece">Piece</option><option value="box">Box</option></select></label><button className="primary-btn" type="submit">Add fruit</button></form></Panel>
      <Panel title="Catalogue summary" subtitle="Your current fruit catalogue"><div className="big-number">{fruits.length}<small> registered varieties</small></div><p className="muted">Each fruit can have its own shelf-life and replenishment settings for this vendor.</p></Panel>
    </div>
    <Panel title="Vendor fruit settings" subtitle="Adjust shelf life and restocking parameters for each item">
      <Table
        columns={[
          { label: "Fruit", render: (r) => <b>{r.fruit_name}</b> },
          {
            label: "Shelf life",
            render: (r) => editing === r.id ? (
              <input
                className="inline-input"
                type="number"
                value={config[r.id]?.spoilage_days ?? r.spoilage_days}
                onChange={(e) => setConfig({
                  ...config,
                  [r.id]: { ...config[r.id], spoilage_days: e.target.value }
                })}
              />
            ) : `${r.spoilage_days} days`
          },
          {
            label: "Safety stock",
            render: (r) => editing === r.id ? (
              <input
                className="inline-input"
                type="number"
                value={config[r.id]?.safety_stock ?? r.safety_stock}
                onChange={(e) => setConfig({
                  ...config,
                  [r.id]: { ...config[r.id], safety_stock: e.target.value }
                })}
              />
            ) : `${r.safety_stock} kg`
          },
          {
            label: "Lead time",
            render: (r) => editing === r.id ? (
              <input
                className="inline-input"
                type="number"
                value={config[r.id]?.lead_time_days ?? r.lead_time_days}
                onChange={(e) => setConfig({
                  ...config,
                  [r.id]: { ...config[r.id], lead_time_days: e.target.value }
                })}
              />
            ) : `${r.lead_time_days} days`
          },
          {
            label: "Target stock",
            render: (r) => editing === r.id ? (
              <input
                className="inline-input"
                type="number"
                value={config[r.id]?.target_stock ?? r.target_stock}
                onChange={(e) => setConfig({
                  ...config,
                  [r.id]: { ...config[r.id], target_stock: e.target.value }
                })}
              />
            ) : `${r.target_stock} kg`
          },
          {
            label: "Action",
            render: (r) => editing === r.id ? (
              <button className="small-btn" onClick={() => saveSettings(r.id)}>Save</button>
            ) : (
              <button className="small-btn ghost" onClick={() => setEditing(r.id)}>Edit</button>
            )
          }
        ]}
        rows={settings}
        empty="Run the seed script to load demo fruit settings."
      />
    </Panel>
  </>;
}

function Inventory({rows}) {
  const [expanded,setExpanded]=useState(null);
  return <><PageIntro title="Inventory" subtitle="Live stock position calculated from the remaining quantity in every batch."/><div className="stats-grid compact"><Stat label="Fruit types" value={rows.length} note="In catalogue" icon={Apple}/><Stat label="Total stock" value={`${qty(rows.reduce((a,r)=>a+r.stock,0))} kg`} note="Current available quantity" icon={Package} tone="blue"/><Stat label="Active batches" value={rows.reduce((a,r)=>a+r.batches.length,0)} note="With remaining quantity" icon={ShoppingCart} tone="orange"/></div><Panel title="Stock by fruit" subtitle="Select a row to inspect its individual batches"><Table columns={[{label:"Fruit",render:r=><button className="row-expander" onClick={()=>setExpanded(expanded===r.fruit_id?null:r.fruit_id)}>{expanded===r.fruit_id?"▾":"▸"} <b>{r.fruit_name}</b></button>},{label:"Available stock",render:r=><b>{qty(r.stock)} {r.unit}</b>},{label:"Active batches",render:r=>r.batches.length},{label:"Nearest expiry",render:r=>r.batches[0]?.expiry_date||"—"},{label:"Stock status",render:r=><span className={`pill ${r.stock>0?"good":"neutral"}`}>{r.stock>0?"In stock":"Out of stock"}</span>}]} rows={rows} empty="No inventory yet. Record a purchase to add stock."/>
      {rows.filter(r=>expanded===r.fruit_id).map(r=><div className="batch-detail" key={r.fruit_id}><h4>{r.fruit_name} · Batch details</h4><Table columns={[{label:"Batch code",key:"batch_code"},{label:"Expiry date",key:"expiry_date"},{label:"Remaining",render:b=>`${qty(b.quantity_remaining)} ${r.unit}`},{label:"Unit cost",render:b=>money(b.unit_cost)}]} rows={r.batches}/></div>)}
    </Panel></>;
}

function Purchases({fruits,rows,request}) {
  const [form,setForm]=useState({fruit_id:"",quantity:"",unit_cost:"",purchase_date:today(),expiry_date:"",supplier:""});
  const submit=e=>{e.preventDefault();request(async()=>{await api.post("/purchases",{...form,fruit_id:Number(form.fruit_id),quantity:Number(form.quantity),unit_cost:Number(form.unit_cost||0),expiry_date:form.expiry_date||null});setForm({...form,quantity:"",unit_cost:"",expiry_date:"",supplier:""});});};
  return <><PageIntro title="Purchases" subtitle="Record supplier purchases. Every purchase automatically creates an inventory batch."/><Panel title="Record a purchase" subtitle="Expiry date is optional; if omitted, shelf life settings are used."><form className="form-grid six" onSubmit={submit}><label>Fruit<select required value={form.fruit_id} onChange={e=>setForm({...form,fruit_id:e.target.value})}><option value="">Select fruit</option>{fruits.map(f=><option key={f.id} value={f.id}>{f.name}</option>)}</select></label><label>Quantity<input required type="number" min="0.001" step="0.001" value={form.quantity} onChange={e=>setForm({...form,quantity:e.target.value})} placeholder="0.00"/></label><label>Unit cost (₹)<input type="number" min="0" step="0.01" value={form.unit_cost} onChange={e=>setForm({...form,unit_cost:e.target.value})} placeholder="0.00"/></label><label>Purchase date<input required type="date" value={form.purchase_date} onChange={e=>setForm({...form,purchase_date:e.target.value})}/></label><label>Expiry date<input type="date" value={form.expiry_date} onChange={e=>setForm({...form,expiry_date:e.target.value})}/></label><label>Supplier<input value={form.supplier} onChange={e=>setForm({...form,supplier:e.target.value})} placeholder="Supplier name"/></label><button className="primary-btn" type="submit">Save purchase & add stock</button></form></Panel><Panel title="Purchase history" subtitle="Latest 200 purchase records"><Table columns={[{label:"Date",key:"purchase_date"},{label:"Fruit",render:r=><b>{r.fruit_name}</b>},{label:"Quantity",render:r=>`${qty(r.quantity)} kg`},{label:"Unit cost",render:r=>money(r.unit_cost)},{label:"Supplier",render:r=>r.supplier||"—"},{label:"Expiry",key:"expiry_date"}]} rows={rows} empty="No purchases recorded yet."/></Panel></>;
}

function Sales({fruits,rows,request}) {
  const [form,setForm]=useState({fruit_id:"",quantity:"",unit_price:"",sale_date:today()});
  const submit=e=>{e.preventDefault();request(async()=>{await api.post("/sales",{...form,fruit_id:Number(form.fruit_id),quantity:Number(form.quantity),unit_price:Number(form.unit_price||0)});setForm({...form,quantity:"",unit_price:""});});};
  return <><PageIntro title="Daily sales" subtitle="Record sales and let the FEFO engine consume the earliest-expiring stock first."/><Panel title="Record a sale" subtitle="The transaction is rejected if sufficient unexpired stock is not available."><form className="form-grid" onSubmit={submit}><label>Fruit<select required value={form.fruit_id} onChange={e=>setForm({...form,fruit_id:e.target.value})}><option value="">Select fruit</option>{fruits.map(f=><option key={f.id} value={f.id}>{f.name}</option>)}</select></label><label>Quantity<input required type="number" min="0.001" step="0.001" value={form.quantity} onChange={e=>setForm({...form,quantity:e.target.value})}/></label><label>Selling price per unit (₹)<input type="number" min="0" step="0.01" value={form.unit_price} onChange={e=>setForm({...form,unit_price:e.target.value})}/></label><label>Sale date<input required type="date" value={form.sale_date} onChange={e=>setForm({...form,sale_date:e.target.value})}/></label><button className="primary-btn" type="submit">Record sale</button></form></Panel><Panel title="Sales history" subtitle="Recent sales transactions"><Table columns={[{label:"Date",key:"sale_date"},{label:"Fruit",render:r=><b>{r.fruit_name}</b>},{label:"Quantity",render:r=>`${qty(r.quantity)} kg`},{label:"Unit price",render:r=>money(r.unit_price)},{label:"Total",render:r=><b>{money(r.total_amount)}</b>}]} rows={rows} empty="No sales recorded yet."/></Panel></>;
}

function Spoilage({rows,inventory,request}) {
  const batches=inventory.flatMap(r=>r.batches.map(b=>({...b,fruit_name:r.fruit_name,unit:r.unit})));
  const [form,setForm]=useState({batch_id:"",quantity:"",reason:"Damaged",recorded_date:today()});
  const submit=e=>{e.preventDefault();request(async()=>{await api.post("/spoilage",{...form,batch_id:Number(form.batch_id),quantity:Number(form.quantity)});setForm({...form,quantity:""});});};
  return <><PageIntro title="Spoilage tracking" subtitle="Record damaged or expired stock and keep your available inventory accurate."/><Panel title="Record spoilage" subtitle="Select the batch affected. Quantity cannot exceed its remaining stock."><form className="form-grid" onSubmit={submit}><label>Inventory batch<select required value={form.batch_id} onChange={e=>setForm({...form,batch_id:e.target.value})}><option value="">Select batch</option>{batches.map(b=><option key={b.id} value={b.id}>{b.fruit_name} · {b.batch_code} · {qty(b.quantity_remaining)} {b.unit} left</option>)}</select></label><label>Quantity<input required type="number" min="0.001" step="0.001" value={form.quantity} onChange={e=>setForm({...form,quantity:e.target.value})}/></label><label>Reason<select value={form.reason} onChange={e=>setForm({...form,reason:e.target.value})}><option>Damaged</option><option>Overripe</option><option>Expired</option><option>Quality issue</option><option>Other</option></select></label><label>Recorded date<input required type="date" value={form.recorded_date} onChange={e=>setForm({...form,recorded_date:e.target.value})}/></label><button className="primary-btn" type="submit">Record spoilage</button></form></Panel><Panel title="Spoilage history" subtitle="Recent stock loss records"><Table columns={[{label:"Date",key:"recorded_date"},{label:"Fruit",render:r=><b>{r.fruit_name}</b>},{label:"Batch",render:r=>`#${r.batch_id}`},{label:"Quantity",render:r=>`${qty(r.quantity)} kg`},{label:"Reason",key:"reason"}]} rows={rows} empty="No spoilage records. Great work!"/></Panel></>;
}

function Analytics({weekly,predictions}) {
  return <><PageIntro title="Sales & demand analytics" subtitle="Understand recent movement and use a weighted moving average to estimate near-term demand."/><div className="dashboard-grid"><Panel title="Weekly sales quantity" subtitle="Last seven calendar days"><div className="chart tall"><ResponsiveContainer width="100%" height="100%"><BarChart data={weekly.daily}><CartesianGrid strokeDasharray="3 3" vertical={false}/><XAxis dataKey="date" tickFormatter={v=>new Date(v+"T00:00:00").toLocaleDateString("en-IN",{weekday:"short"})}/><YAxis/><Tooltip/><Bar dataKey="quantity" name="Quantity (kg)" fill="#23966a" radius={[6,6,0,0]}/></BarChart></ResponsiveContainer></div></Panel><Panel title="Revenue trend" subtitle="Daily sales value"><div className="chart tall"><ResponsiveContainer width="100%" height="100%"><BarChart data={weekly.daily}><CartesianGrid strokeDasharray="3 3" vertical={false}/><XAxis dataKey="date" tickFormatter={v=>new Date(v+"T00:00:00").toLocaleDateString("en-IN",{weekday:"short"})}/><YAxis/><Tooltip formatter={v=>money(v)}/><Bar dataKey="revenue" name="Revenue" fill="#5b8def" radius={[6,6,0,0]}/></BarChart></ResponsiveContainer></div></Panel></div><Panel title="Demand forecast" subtitle="7-day forecast based on weighted average of recent daily sales"><Table columns={[{label:"Fruit",render:r=><b>{r.fruit_name}</b>},{label:"Avg. daily demand",render:r=>`${qty(r.average_daily_demand)} kg`},{label:"Forecast demand",render:r=>`${qty(r.forecast_quantity)} kg`},{label:"Current stock",render:r=>`${qty(r.current_stock)} kg`},{label:"Safety stock",render:r=>`${qty(r.safety_stock)} kg`}]} rows={predictions} empty="Forecasts will appear when the service is available."/></Panel></>;
}

function Restocking({rows}) {
  const ordered=[...rows].sort((a,b)=>b.suggested_quantity-a.suggested_quantity);
  return <><PageIntro title="Restocking recommendations" subtitle="Suggested purchase quantities account for target stock, recent demand, lead time and safety stock."/><div className="stats-grid compact"><Stat label="Items to replenish" value={rows.filter(r=>r.needs_restock).length} note="Active fruit settings" icon={AlertTriangle} tone="orange"/><Stat label="Items on track" value={rows.filter(r=>!r.needs_restock).length} note="No purchase suggested" icon={Package}/><Stat label="Total suggested quantity" value={`${qty(rows.reduce((a,r)=>a+r.suggested_quantity,0))} kg`} note="Across all fruit varieties" icon={ShoppingCart} tone="blue"/></div><Panel title="Purchase planning" subtitle="Prioritize fruits with the largest replenishment gap"><Table columns={[{label:"Fruit",render:r=><b>{r.fruit_name}</b>},{label:"Current stock",render:r=>`${qty(r.current_stock)} kg`},{label:"7-day demand",render:r=>`${qty(r.forecast_quantity)} kg`},{label:"Target stock",render:r=>`${qty(r.target_stock)} kg`},{label:"Lead time",render:r=>`${r.lead_time_days} days`},{label:"Suggested order",render:r=><b className={r.needs_restock?"text-orange":"text-green"}>{qty(r.suggested_quantity)} kg</b>},{label:"Status",render:r=><span className={`pill ${r.needs_restock?"warning":"good"}`}>{r.needs_restock?"Order recommended":"Sufficient"}</span>}]} rows={ordered} empty="No recommendations available."/></Panel><div className="info-note"><b>How is this calculated?</b><p>FruitSense calculates a weighted moving average from the most recent seven days of sales. It estimates demand during lead time, adds safety stock, compares that requirement with current stock and recommends the gap up to the configured target stock.</p></div></>;
}
