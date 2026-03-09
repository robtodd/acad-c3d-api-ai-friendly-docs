Manages the Superelevation Diagram.
A SuperelevationDiagram is used to display...

## Inheritance Hierarchy

SystemObject\
  SystemMarshalByRefObject\
    DisposableWrapper\
      RXObject\
        Drawable\
          DBObject\
            Entity\
              Curve\
                Entity\
                  [Autodesk.Civil.DatabaseServicesEntity](Entity.md)\
                    Autodesk.Civil.DatabaseServicesSuperelevationView\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.8.0.1516

## Syntax

#### C#

```
public sealed class SuperelevationView : Entity
```

#### VB

```
Public NotInheritable Class SuperelevationView
	Inherits Entity
```

#### C++

```
public ref class SuperelevationView sealed : public Entity
```

The SuperelevationView type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [AlignmentId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/15aae34b-c1ed-81d2-7f19-eb84ee719605.htm) | get the alignment id for that super elevation. |
|  | [Application](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/6c8eb140-7eee-7c6f-e283-52289fa12db1.htm) | Gets the Application. Not currently implemented.  (Inherited from [Entity](Entity.md)) |
|  | [Description](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/751d9a84-e54f-fe00-8ed3-fcd5e0a052f1.htm) | Gets or sets the Entity object's description.  (Inherited from [Entity](Entity.md)) |
|  | [DisplayName](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/2629052f-fc61-f600-baa0-f5bc5ba3e4c7.htm) | Gets the Entity object's display name.  (Inherited from [Entity](Entity.md)) |
|  | [Document](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/af463576-0cf6-322d-27b6-7eb56f9e669f.htm) | Gets the Document. Not currently implemented.  (Inherited from [Entity](Entity.md)) |
|  | [FingerPrint](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/ae0e32a3-5a2e-2e79-5ea4-0fb99e170476.htm) | Gets or sets FingerPrint of the Entity.  (Inherited from [Entity](Entity.md)) |
|  | [FolderId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/1b239e15-c3a2-eda5-2a3a-5c9c40d54078.htm) | Gets the folder ObjectId of the Entity Returns ObjectId::Null if the Entity is located in root folder  (Inherited from [Entity](Entity.md)) |
|  | [IsCWSReferenceObject](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/baa311eb-b969-c6a7-36fb-35b50fec725e.htm) | Gets whether the Entity is a Civil Worksharing reference object. A Civil Worksharing reference object is a Civil object shared to Shared Space. It is not editable. But it can be updated to the new version in the Shared Space.  (Inherited from [Entity](Entity.md)) |
|  | [IsCWSSourceObject](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/a4314eed-319f-dcb5-71df-2c94f905762a.htm) | Gets whether the Entity is a Civil Worksharing source object. A Civil Worksharing source object is a Civil object shared to Shared Space. It is editable and can be updated to Shared Space.  (Inherited from [Entity](Entity.md)) |
|  | [IsPartialReferenceObject](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/230a34c2-321a-1d9e-410f-6b68cd8b9e00.htm) | Gets whether the surface is partial reference surface.  (Inherited from [Entity](Entity.md)) |
|  | [IsReadOnlyReferenceObject](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/1b13576f-032f-00cb-6608-e8d296d4aff2.htm) | Gets whether the Entity is a readonly reference object. A readonly reference object is either a data shortcut referece object or a Civil Worksharing reference object.  (Inherited from [Entity](Entity.md)) |
|  | [IsReferencedSourceExisting](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/fe81e385-4784-0d7e-5f43-62b35e998727.htm) | For reference object (IsReferenceObject == true), it will try to get its source entity while opening a drawing. This indicates whether the reference object has source entity.  (Inherited from [Entity](Entity.md)) |
|  | [IsReferenceObject](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/fe937bd1-a2fb-247f-77dd-bc9792126591.htm) | Gets whether the Entity is a reference object. A reference object is located in another drawing, and linked using a data shortcut or Vault. If the entity is native to the current drawing this property returns false; if it is being referenced via data shortcuts or AutoCAD Vault it returns true.  (Inherited from [Entity](Entity.md)) |
|  | [IsReferenceStale](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/68011554-3b75-81b6-8b4a-d44de36e91c2.htm) | For reference objects (IsReferenceObject == true), gets whether the Entity object's reference is stale.  (Inherited from [Entity](Entity.md)) |
|  | [IsReferenceSubObject](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/ec05972c-a5c2-60a0-4d73-e1e090481e43.htm) | For reference objects (IsReferenceObject == true), gets whether the Entity is a reference subobject. For example, when iterating through the structure of a pipe network referenced from another drawing, this property is true for each entity.  (Inherited from [Entity](Entity.md)) |
|  | [IsReferenceValid](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/14ccd879-453f-ac71-9ee7-9ea6aa76f24f.htm) | For reference objects (IsReferenceObject == true), gets whether the Entity object's reference is valid.  (Inherited from [Entity](Entity.md)) |
|  | [IsUsed](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/58470582-4e3c-e5af-7ca7-6e63c595c5e9.htm) | Gets whether the style is used by other objects in the current drawing.  (Inherited from [Entity](Entity.md)) |
|  | [Location](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/ba967412-890f-db83-ba99-4d3585ece056.htm) | Get of Set the location of the superelevation |
|  | [Name](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/124ec750-1b7b-7c09-e65d-5967901a0606.htm) | Gets or sets the Entity object's name.  (Inherited from [Entity](Entity.md)) |
|  | [RangeOption](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/f161aa5e-2d63-d26a-4657-f82b5ac38a4d.htm) | Gets or sets the graph range option. |
|  | [ShowToolTip](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/c92ebb30-3209-0eb4-00f6-5fe43986f900.htm) | Gets or sets whether to show tooltips for the Entity.  (Inherited from [Entity](Entity.md)) |
|  | [StationEnd](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/7ce2bc8f-0746-f8e8-2e66-57e6e4a427b0.htm) | Get the Station range end |
|  | [StationStart](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/d232e43e-a658-4eac-bf0d-4717e4463cbd.htm) | Get the Station range start |
|  | [StyleId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/38b821d2-a37d-1273-418d-dc413458994c.htm) | Sets the SuperelevationView's style by ObjectId.  (Overrides [EntityStyleId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/8ca3cbb7-8f41-cfb4-e030-d60289478846.htm)) |
|  | [StyleName](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/1b642b40-2d4b-1d6b-ed7d-97cd645ade91.htm) | Gets or sets the Entity object's style name.  (Inherited from [Entity](Entity.md)) |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [ComputeFingerPrint](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/cb83fa6b-3ad5-fb58-59d8-b6d75ecc0da9.htm) | Compute FingerPrint of the Entity.  (Inherited from [Entity](Entity.md)) |
|  | [Create(ObjectId, String, String, Boolean, String, String, Point3d)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/0de0a2a6-5ec9-2fa9-6cd0-fc5d27ef57dd.htm) |  |
|  | [Create(CivilDocument, String, String, String, Boolean, String, String, Point3d)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/719a086c-5fac-6fb2-2bde-74ee88b26ffa.htm) |  |
|  | [CreatePolyline](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/b601f28a-4912-35cd-ed5f-ee131e002a17.htm) |  |
|  | [GetPolylineColor](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/326fc9a0-e526-1b53-c42a-dc77beca535a.htm) |  |
|  | [GetPolylineVisible](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/4f44f36b-e56e-4d65-8fc9-562fdb37f34e.htm) |  |
|  | [GetReferenceInfo](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/e00188ee-9ed6-8663-c7f5-cbc64fdc2399.htm) | For Data Shortcut reference entity (IsReferenceObject == true), gets the entity's reference information.  (Inherited from [Entity](Entity.md)) |
|  | [GetStationAndCrossSlope](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/7c4a4462-b0e9-a32e-5351-e94be9e9bbb8.htm) |  |
|  | [SetPolylineColor](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/b807edde-31bb-9ca8-4da4-a304423b7e87.htm) |  |
|  | [SetPolylineVisible](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/2059219f-decf-481f-6517-fd1f9aeb1e50.htm) |  |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
