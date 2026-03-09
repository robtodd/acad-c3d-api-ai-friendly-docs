A single data record for a Part object.

## Inheritance Hierarchy

SystemObject\
  Autodesk.Civil.DatabaseServicesPartDataRecord\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.7.0.1276

## Syntax

#### C#

```
public sealed class PartDataRecord : IDisposable
```

#### VB

```
Public NotInheritable Class PartDataRecord
	Implements IDisposable
```

#### C++

```
public ref class PartDataRecord sealed : IDisposable
```

The PartDataRecord type exposes the following members.

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [Dispose](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/911087de-7728-3fea-36aa-04201bb57ae7.htm) | Releases all resources used by the PartDataRecord |
|  | [GetAllDataFields](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/18d4d044-0bc7-59df-a64b-2c108fc695ba.htm) | Gets all data fields. |
|  | [GetDataFieldBy(PartContextType)](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/ad59b1ac-963d-fd91-c5da-2ca625436cfb.htm) | Gets the object of DataField by Context. |
|  | [GetDataFieldBy(String)](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/e06bbc96-d435-22f7-adf2-3665153bec55.htm) | Gets the object of DataField by Name. |
|  | [GetDataFieldBy(PartContextType, Int32)](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/b2ea822e-2dc0-67dc-fbc2-6a30f630dae4.htm) | Gets the object of DataField by Context and index. |
|  | [GetMaxIndex](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/43bd5af5-1e12-c67c-7d95-ec64813e2070.htm) | Gets the maximum index of one context type. |
|  | [GetSupportedContexts](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/34396bd2-472e-d9c0-3543-d02601e42ca1.htm) | Gets the collection of supported ContextType. |

## Remarks

To edit the value of a PartDataField, you must open the Part (Pipe or Structure) for write, get a reference to
the Part object's PartData property (type PartDataRecord), modify the PartDatafield value, and then re-set
the Part's PartData. See the example code.
A similar procedure is required for editing a PartSize. See the example code for PartSize for a sample.

## Example

####

```
 1[CommandMethod("pipemann")]
 2public void getPipeManning () {
 3    Autodesk.AutoCAD.EditorInput.Editor ed = Application.DocumentManager.MdiActiveDocument.Editor;
 4    PromptEntityOptions opt = new PromptEntityOptions("\nSelect a Pipe");
 5    opt.SetRejectMessage("\nObject must be a pipe.");
 6    opt.AddAllowedClass(typeof(Pipe), false);
 7    ObjectId pipeID = ed.GetEntity(opt).ObjectId;
 8
 9    CivilDocument doc = CivilApplication.ActiveDocument;
10
11    using ( Transaction ts = Application.DocumentManager.MdiActiveDocument.Database.TransactionManager.StartTransaction() ) {
12        Pipe PipeEle = ts.GetObject(pipeID, OpenMode.ForWrite) as Pipe;
13        // Save a reference to the PartData to restore later:
14        PartDataRecord record = PipeEle.PartData;
15        // Get a copy of the data:
16        PartDataField PartDataFld = record.GetDataFieldBy(PartContextType.FlowAnalysisManning);
17        // Change the inner data of the copy:
18        PartDataFld.Value = 0.44;
19        // Re-set the PartData property.  The data will not be updated without this step.
20        PipeEle.PartData = record;
21        ed.WriteMessage("Manning value is now: {0}", PartDataFld.Value);
22        ts.Commit();
23    }
24}
```

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
