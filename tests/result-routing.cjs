// Replay the installed vendor's real completion handler with synthetic fixtures.
const fs = require('node:fs');
const vm = require('node:vm');
const source = fs.readFileSync(process.argv[2], 'utf8');
const profiles = [
  { marker:'na=async(_0x54f13c,_0x32fe6e)', end:',ur=async', context:'fr',
    onboarding:'_0x583048', insert:'_0xcc3f61', log:'pe', record:'pr',
    mode:'_0x42169d', blocked:'hr', card:'_0x27caf6' },
  { marker:'ta=async(_0x52d5ad,_0xf39fb3)', end:',dr=async', context:'ur',
    onboarding:'_0x3401b2', insert:'_0x5dca96', log:'fe', record:'hr',
    mode:'_0x3d2f7d', blocked:'fr', card:'_0x49f861' },
  { marker:'ra=async(', end:',ur=async', context:'fr',
    onboarding:'_0x1a6f57', insert:'_0x3d4afa', log:'fe', record:'pr',
    mode:'_0x17fbcd', blocked:'hr', card:'_0x814f0e' },
];
const profile = profiles.find(p => source.includes(p.marker));
if (!profile) throw Error('Unsupported vendor result handler');
const start = source.indexOf(profile.marker);
const end = source.indexOf(profile.end, start);
if (end < 0) throw Error('Unsupported vendor result handler');
const handler = source.slice(start + 3, end);
async function run(focused, editable, blocked) {
  const seen = { insert: 0, card: 0 };
  const context = vm.createContext({
    window: { ipcRenderer: { invoke: async () => focused } },
    [profile.context]: async () => [{}, {input_capabilities: {is_editable: editable}}],
    [profile.onboarding]: () => false,
    [profile.insert]: async () => { seen.insert++; },
    [profile.log]: () => {}, [profile.record]: () => {},
    [profile.mode]: {VOICE_COMMAND:'voice_command'},
    [profile.blocked]: async () => !blocked,
    [profile.card]: async () => { seen.card++; },
  });
  const fn = vm.runInContext('(' + handler + ')', context);
  await fn({refinedText:'Synthetic answer',userPrompt:'Synthetic question',webMetadata:{}}, '');
  return seen;
}
(async () => {
  for (const [name,focused,editable,blocked,expected] of [
    ['No input context, insertion-classified app',false,false,true,{insert:0,card:1}],
    ['No input context, stale editable hint',false,true,false,{insert:0,card:1}],
    ['Focused editable input preserves vendor routing',true,true,false,{insert:1,card:0}],
  ]) {
    const actual = await run(focused,editable,blocked);
    if (JSON.stringify(actual)!==JSON.stringify(expected)) throw Error(name+': '+JSON.stringify(actual)+' expected '+JSON.stringify(expected));
    console.log('PASS: '+name);
  }
})().catch(error=>{console.error(error.message);process.exit(1)});
