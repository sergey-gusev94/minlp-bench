from pathlib import Path
import hashlib,json,tarfile
O=Path('/home/sgusev/work/minlp-theory-speed-20261030/official-data-reviews/discopt-affine-correction-41205577690-a');N=Path('/home/sgusev/worktrees/minlp-campaign-report/report/data/discopt-affine-correction-results-41205577690')
index=json.loads((N/'EVIDENCE-MEMBERS.json').read_text());archive=N/'evidence.tar.gz';assert archive.stat().st_size==index['archive']['bytes'] and hashlib.sha256(archive.read_bytes()).hexdigest()==index['archive']['sha256']
observed={}
with tarfile.open(archive,mode='r|gz') as stream:
 for member in stream:
  assert member.isfile() and member.name.removeprefix('payload/') not in observed and not Path(member.name).is_absolute() and '..' not in Path(member.name).parts
  data=stream.extractfile(member).read();entry={'bytes':len(data),'sha256':hashlib.sha256(data).hexdigest()};assert entry==index['all_members'][member.name.removeprefix('payload/')],member.name;observed[member.name.removeprefix('payload/')]=entry
assert set(observed)==set(index['all_members']) and len(observed)==409
(O/'custody-r2.json').write_text(json.dumps({'status':'PASS_SELECTED_DATA_ONLY_ARCHIVE','members':observed,'checks':len(observed)+3,'archive_sha256':index['archive']['sha256'],'every_selected_member_physically_data_read':True,'archived_members_executed':False,'heavy_source_archive_physically_recertified':False},indent=2)+'\n');print(len(observed))
