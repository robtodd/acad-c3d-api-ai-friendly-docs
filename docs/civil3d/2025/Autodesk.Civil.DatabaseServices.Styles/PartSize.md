Pipe network part size filter.

## Inheritance Hierarchy

SystemObject\
  SystemMarshalByRefObject\
    DisposableWrapper\
      RXObject\
        Drawable\
          DBObject\
            [Autodesk.Civil.DatabaseServicesDBObject](../Autodesk.Civil.DatabaseServices/DBObject.md)\
              Autodesk.Civil.DatabaseServices.StylesPartSize\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices.Styles](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.7.0.1276

## Syntax

#### C#

```
public sealed class PartSize : DBObject
```

#### VB

```
Public NotInheritable Class PartSize
	Inherits DBObject
```

#### C++

```
public ref class PartSize sealed : public DBObject
```

The PartSize type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [Application](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/f85d82b8-ee0e-aad0-e206-59b3ca466dfb.htm) | Gets the Application associated with the DBObject. Not implemented.  (Inherited from [DBObject](../Autodesk.Civil.DatabaseServices/DBObject.md)) |
|  | [Description](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/382b5594-e8ce-5125-679e-79053902c674.htm) | Gets or sets the description.  (Inherited from [DBObject](../Autodesk.Civil.DatabaseServices/DBObject.md)) |
|  | [Document](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/872a64f4-e143-849d-43bd-302528e0cbac.htm) | Gets the Document associated with the DBObject. Not implemented.  (Inherited from [DBObject](../Autodesk.Civil.DatabaseServices/DBObject.md)) |
|  | [IsUsed](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/1a75c963-badb-6408-4c7d-4ced62451b84.htm) | Gets whether the style is used by other objects in the current drawing.  (Inherited from [DBObject](../Autodesk.Civil.DatabaseServices/DBObject.md)) |
|  | [MaterialStyleId](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/7e019871-74ce-83e1-da0c-6d3bff612e63.htm) | Gets or sets the object id of the material style to apply side by side with the part size. |
|  | [Name](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/5c5690ac-8373-64e2-d70e-2f2c8e729eb8.htm) | Gets or sets the name.  (Inherited from [DBObject](../Autodesk.Civil.DatabaseServices/DBObject.md)) |
|  | [PartStyleId](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/d9d3d59e-cf76-7c24-2511-f1cfa7d8aec8.htm) | Gets or sets the object id of the part style to apply side by side with the part size. |
|  | [PayItems](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/5f79d786-ad16-a55c-b871-6da3f03ff0b7.htm) | Gets or Sets the payitem list. |
|  | [RulesStyleId](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/fbf39393-5a00-d889-dd41-cb5a26360f7c.htm) | Gets or sets the object id of the rule set style to apply side by side with the part size. |
|  | [SizeDataRecord](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/4811d1e2-9521-1324-363b-9a9eff5f84c0.htm) | Gets the serialized catalog part size record. |

## Remarks

To edit the value of a PartDataField in a PartSize.SizeDataRecord, you must open the PartSize for write, get a reference to
the object's SizeDataRecord property (type PartDataRecord), modify the PartDatafield value, and then re-set
the PartSize object's PartData. See the example code.

## Example

####

```
 1[CommandMethod("testSizeDataRecord")]
 2public void testSizeDataRecord () {
 3    Transaction ts = Application.DocumentManager.MdiActiveDocument.Database.TransactionManager.StartTransaction();
 4
 5    PartsListCollection col = CivilApplication.ActiveDocument.Styles.PartsListSet;
 6    PartsList partList1 = ts.GetObject(col["Standard"], OpenMode.ForWrite) as PartsList;
 7    PartFamily partFamily = ts.GetObject(partList1["Concrete Pipe"], OpenMode.ForWrite) as PartFamily;
 8    PartSize partSize = ts.GetObject(partFamily["12 inch Concrete Pipe"], OpenMode.ForWrite) as PartSize;
 9
10    // Save a reference to the SizeDataRecord to restore later.
11    PartDataRecord record = partSize.SizeDataRecord;
12    PartDataField field = record.GetDataFieldBy(PartContextType.MinCurveRadius);
13    field.Value = 1.0;
14    double newVal = ( double )field.Value;
15
16    // Re-set the SizeDataRecord property.  The data will not be saved without this step.
17    partSize.SizeDataRecord = record;
18
19    ts.Commit();
20}
```

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices.Styles Namespace](_index.md)
