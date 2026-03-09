Pattern for the cross section of a corridor. Made up of multiple Subassembly objects.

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
                    [Autodesk.Civil.DatabaseServicesGeoEntity](GeoEntity.md)\
                      Autodesk.Civil.DatabaseServicesAssembly\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.8.0.1516

## Syntax

#### C#

```
public sealed class Assembly : GeoEntity
```

#### VB

```
Public NotInheritable Class Assembly
	Inherits GeoEntity
```

#### C++

```
public ref class Assembly sealed : public GeoEntity
```

The Assembly type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [Application](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/6c8eb140-7eee-7c6f-e283-52289fa12db1.htm) | Gets the Application. Not currently implemented.  (Inherited from [Entity](Entity.md)) |
|  | [CodeSetStyleId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/3829141a-d9ed-a511-54f4-7c9d6b976828.htm) | Gets or sets the CodeSetStyle Id. |
|  | [CodeSetStyleName](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/e41e272b-f549-b898-2b90-2f2bf75d1529.htm) | Gets or sets the CodeSetStyle by name. |
|  | [Description](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/751d9a84-e54f-fe00-8ed3-fcd5e0a052f1.htm) | Gets or sets the Entity object's description.  (Inherited from [Entity](Entity.md)) |
|  | [DisplayName](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/2629052f-fc61-f600-baa0-f5bc5ba3e4c7.htm) | Gets the Entity object's display name.  (Inherited from [Entity](Entity.md)) |
|  | [Document](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/af463576-0cf6-322d-27b6-7eb56f9e669f.htm) | Gets the Document. Not currently implemented.  (Inherited from [Entity](Entity.md)) |
|  | [FingerPrint](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/ae0e32a3-5a2e-2e79-5ea4-0fb99e170476.htm) | Gets or sets FingerPrint of the Entity.  (Inherited from [Entity](Entity.md)) |
|  | [FolderId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/1b239e15-c3a2-eda5-2a3a-5c9c40d54078.htm) | Gets the folder ObjectId of the Entity Returns ObjectId::Null if the Entity is located in root folder  (Inherited from [Entity](Entity.md)) |
|  | [Groups](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/9753ae9f-7512-a48d-7c97-92f56e1e2401.htm) | Gets the collection of assembly group. |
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
|  | [Location](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/62d7b1c5-a164-13e5-243a-7dde79e79d68.htm) | Gets or sets the assembly location. |
|  | [Name](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/124ec750-1b7b-7c09-e65d-5967901a0606.htm) | Gets or sets the Entity object's name.  (Inherited from [Entity](Entity.md)) |
|  | [OffsetAssemblies](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/f149f796-7717-ded9-0aa1-a96f1ecfca83.htm) | Gets the OffsetAssemblyCollection. |
|  | [ShowToolTip](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/c92ebb30-3209-0eb4-00f6-5fe43986f900.htm) | Gets or sets whether to show tooltips for the Entity.  (Inherited from [Entity](Entity.md)) |
|  | [StyleId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/6fed8d5e-88f6-1f87-7333-89b35c9bfcc4.htm) | Sets the Assembly Style Id.  (Overrides [EntityStyleId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/8ca3cbb7-8f41-cfb4-e030-d60289478846.htm)) |
|  | [StyleName](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/33cb876f-6f2f-0e1d-34ec-99e2d7d7068b.htm) | Sets the Assembly Style by name.  (Overrides [EntityStyleName](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/1b642b40-2d4b-1d6b-ed7d-97cd645ade91.htm)) |
|  | [Type](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/dbd2c4f2-f3c3-4741-1bb7-2507b5e679e5.htm) | Gets or sets the Assembly Type. |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [AddSubassembly(ObjectId)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/8b3ee135-ff69-9098-c6d5-61207361c49b.htm) | Adds a subassembly to the assembly. |
|  | [AddSubassembly(ObjectId, Point)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/73cadec3-9dee-8246-fdf8-652428c9ef28.htm) | Adds a subassembly to the assembly and hooks to the specified point of a subassembly. |
|  | [ComputeFingerPrint](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/cb83fa6b-3ad5-fb58-59d8-b6d75ecc0da9.htm) | Compute FingerPrint of the Entity.  (Inherited from [Entity](Entity.md)) |
|  | [CopySubassembly(ObjectId)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/15072f16-f392-d4f9-f854-60c73fc24e65.htm) | Copies a subassembly to the assembly. |
|  | [CopySubassembly(ObjectId, Point)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/18d919f2-429e-75ba-f684-ae701e4b7969.htm) | Copies a subassembly to the assembly and hooks to the specified point of a subassembly. |
|  | [GetOffsetBaselineNames](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/6ebe0e14-9307-0f6e-cf1b-94b0b615a1e5.htm) | Returns all the names of the associated Baseline objects. |
|  | [GetReferenceInfo](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/e00188ee-9ed6-8663-c7f5-cbc64fdc2399.htm) | For Data Shortcut reference entity (IsReferenceObject == true), gets the entity's reference information.  (Inherited from [Entity](Entity.md)) |
|  | [InsertSubassemblyAfter](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/5d463240-ad4f-8ef0-b6dc-2e04334d8c05.htm) | Inserts an unassigned subassembly after a subassembly in the assembly and hooks to the specified point. |
|  | [InsertSubassemblyBefore](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/561fe476-6dda-0f12-5f9b-418a1a7a2f08.htm) | Inserts an unassigned subassembly before a subassembly in the assembly. |
|  | [MirrorSubassembly(ObjectId)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/c820089c-cda6-78be-e82a-9adadd03dbba.htm) | Mirrors a subassembly to the assembly. |
|  | [MirrorSubassembly(ObjectId, Point)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/e70cc2c9-c5b9-df50-96df-1f03d356b8cd.htm) | Mirrors a subassembly to the assembly and hooks to the specified point of a subassembly. |
|  | [ReplaceSubassembly](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/c118cbd2-9169-8f87-75bb-8cff077bf666.htm) | Replaces a subassembly in the assembly with another unassigned subassembly. |

## Remarks

An assembly is a pattern for the cross section of a corridor at a particular station. An assembly consists of a connected
set of subassemblies (Subassembly objects), each of which are linked to a centerpoint or to other subassemblies. When an
Assembly is used to define the cross-section of a corridor, a series of applied assemblies (an object of type AppliedAssembly)
is added to the corridor. Each applied assembly consists of a collection of applied subassemblies.

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
