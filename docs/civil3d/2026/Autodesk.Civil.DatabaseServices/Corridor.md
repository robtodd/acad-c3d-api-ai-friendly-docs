Representation of a roadway. A Roadway follows a 3D path defined by a baseline, and is made up of cross sections
([AppliedAssembly](AppliedAssembly.md)) and feature lines
([FeatureLine](FeatureLine.md)) connecting common points in each
cross section.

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
                    Autodesk.Civil.DatabaseServicesCorridor\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.8.0.1516

## Syntax

#### C#

```
public sealed class Corridor : Entity
```

#### VB

```
Public NotInheritable Class Corridor
	Inherits Entity
```

#### C++

```
public ref class Corridor sealed : public Entity
```

The Corridor type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [Application](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/6c8eb140-7eee-7c6f-e283-52289fa12db1.htm) | Gets the Application. Not currently implemented.  (Inherited from [Entity](Entity.md)) |
|  | [Baselines](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/efb03ce7-91b6-bae3-7f70-2ff19632fb1c.htm) | Gets the collection of baselines in the corridor. |
|  | [CodeSetStyleId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/5c097701-9aca-afbb-2686-626760381842.htm) | Gets or sets the style of the corridor's code set by ObjectId. |
|  | [CodeSetStyleName](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/ec553907-6a7a-6914-23cc-33a9d4242e5c.htm) | Gets or sets the style name of the corridor's code set. |
|  | [CorridorSurfaces](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/7f2c3d51-06cc-410e-173a-66b3ea7470a2.htm) | Gets the collection of corridor surfaces in the corridor. |
|  | [Description](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/751d9a84-e54f-fe00-8ed3-fcd5e0a052f1.htm) | Gets or sets the Entity object's description.  (Inherited from [Entity](Entity.md)) |
|  | [DisplayName](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/2629052f-fc61-f600-baa0-f5bc5ba3e4c7.htm) | Gets the Entity object's display name.  (Inherited from [Entity](Entity.md)) |
|  | [Document](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/af463576-0cf6-322d-27b6-7eb56f9e669f.htm) | Gets the Document. Not currently implemented.  (Inherited from [Entity](Entity.md)) |
|  | [FeatureLineCodeInfos](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/d360c1e6-21fa-bc9c-b1d3-2a1446e7beb9.htm) | Gets the feature line code information collection for the corridor. |
|  | [FingerPrint](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/ae0e32a3-5a2e-2e79-5ea4-0fb99e170476.htm) | Gets or sets FingerPrint of the Entity.  (Inherited from [Entity](Entity.md)) |
|  | [FolderId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/1b239e15-c3a2-eda5-2a3a-5c9c40d54078.htm) | Gets the folder ObjectId of the Entity Returns ObjectId::Null if the Entity is located in root folder  (Inherited from [Entity](Entity.md)) |
|  | [IsCWSReferenceObject](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/baa311eb-b969-c6a7-36fb-35b50fec725e.htm) | Gets whether the Entity is a Civil Worksharing reference object. A Civil Worksharing reference object is a Civil object shared to Shared Space. It is not editable. But it can be updated to the new version in the Shared Space.  (Inherited from [Entity](Entity.md)) |
|  | [IsCWSSourceObject](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/a4314eed-319f-dcb5-71df-2c94f905762a.htm) | Gets whether the Entity is a Civil Worksharing source object. A Civil Worksharing source object is a Civil object shared to Shared Space. It is editable and can be updated to Shared Space.  (Inherited from [Entity](Entity.md)) |
|  | [IsOutOfDate](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/6c16592f-2a62-de7f-c620-c44978b72d87.htm) | Indicates whether the corridor is out-of-date. A corridor becomes out-of-date (needs to be re-built) when changes have been made to its dependent components, such as baselines, profiles, or dependent surfaces. |
|  | [IsPartialReferenceObject](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/230a34c2-321a-1d9e-410f-6b68cd8b9e00.htm) | Gets whether the surface is partial reference surface.  (Inherited from [Entity](Entity.md)) |
|  | [IsReadOnlyReferenceObject](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/1b13576f-032f-00cb-6608-e8d296d4aff2.htm) | Gets whether the Entity is a readonly reference object. A readonly reference object is either a data shortcut referece object or a Civil Worksharing reference object.  (Inherited from [Entity](Entity.md)) |
|  | [IsReferencedSourceExisting](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/fe81e385-4784-0d7e-5f43-62b35e998727.htm) | For reference object (IsReferenceObject == true), it will try to get its source entity while opening a drawing. This indicates whether the reference object has source entity.  (Inherited from [Entity](Entity.md)) |
|  | [IsReferenceObject](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/fe937bd1-a2fb-247f-77dd-bc9792126591.htm) | Gets whether the Entity is a reference object. A reference object is located in another drawing, and linked using a data shortcut or Vault. If the entity is native to the current drawing this property returns false; if it is being referenced via data shortcuts or AutoCAD Vault it returns true.  (Inherited from [Entity](Entity.md)) |
|  | [IsReferenceStale](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/68011554-3b75-81b6-8b4a-d44de36e91c2.htm) | For reference objects (IsReferenceObject == true), gets whether the Entity object's reference is stale.  (Inherited from [Entity](Entity.md)) |
|  | [IsReferenceSubObject](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/ec05972c-a5c2-60a0-4d73-e1e090481e43.htm) | For reference objects (IsReferenceObject == true), gets whether the Entity is a reference subobject. For example, when iterating through the structure of a pipe network referenced from another drawing, this property is true for each entity.  (Inherited from [Entity](Entity.md)) |
|  | [IsReferenceValid](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/14ccd879-453f-ac71-9ee7-9ea6aa76f24f.htm) | For reference objects (IsReferenceObject == true), gets whether the Entity object's reference is valid.  (Inherited from [Entity](Entity.md)) |
|  | [IsUsed](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/58470582-4e3c-e5af-7ca7-6e63c595c5e9.htm) | Gets whether the style is used by other objects in the current drawing.  (Inherited from [Entity](Entity.md)) |
|  | [MaximumTriangleSideLength](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/caf3bfe6-db1a-61a4-6790-ec2761e671cd.htm) | Gets or sets the maximum length of the corridor surface's triangle side. |
|  | [Name](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/124ec750-1b7b-7c09-e65d-5967901a0606.htm) | Gets or sets the Entity object's name.  (Inherited from [Entity](Entity.md)) |
|  | [RebuildAutomatic](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/d13cef22-8cff-3a66-3248-47935861b88c.htm) | Gets or sets the automatic rebuild mode for the corridor. |
|  | [RegionLockMode](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/68209f14-a627-e922-94eb-679b6a76322d.htm) | Gets or sets the corridor's region lock mode. |
|  | [ShowToolTip](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/c92ebb30-3209-0eb4-00f6-5fe43986f900.htm) | Gets or sets whether to show tooltips for the Entity.  (Inherited from [Entity](Entity.md)) |
|  | [SlopePatterns](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/601d8882-abfe-f6ad-b147-0d4b35ee5f2c.htm) | Gets the slope pattern collection for the corridor. |
|  | [StyleId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/f34d3812-2b9c-0471-c7e7-0c4711abcd58.htm) | Sets the Corridor's style Id.  (Overrides [EntityStyleId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/8ca3cbb7-8f41-cfb4-e030-d60289478846.htm)) |
|  | [StyleName](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/ec9c2329-a30a-66fe-7a3b-1edcec1130e2.htm) | Sets the Corridor's style name.  (Overrides [EntityStyleName](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/1b642b40-2d4b-1d6b-ed7d-97cd645ade91.htm)) |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [ComputeFingerPrint](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/cb83fa6b-3ad5-fb58-59d8-b6d75ecc0da9.htm) | Compute FingerPrint of the Entity.  (Inherited from [Entity](Entity.md)) |
|  | [ExportFeatureLinesAsCogoPoints(String, CorridorPointCodeSelector)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/b1885822-e22f-546f-8c7e-dc7c27ea1703.htm) | Exports the corridor feature lines indicated by the specified codes collection as COGO points. |
|  | [ExportFeatureLinesAsCogoPoints(String, CorridorPointCodeSelector, ValueType)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/56682ea9-a0d7-5360-aaae-326ca0332472.htm) | Exports corridor feature lines as COGO points. |
|  | [ExportSolids](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/28f51d61-5e43-f7dc-0492-f61de54ac85b.htm) | Export solids from the corridor and save to target database. |
|  | [GetLinkCodes](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/071cfce3-c06c-efa6-7ee2-8ab72314eb78.htm) | Gets all link codes of the corridor. |
|  | [GetPointCodes](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/da5647b3-acca-99e6-e908-4665a739a560.htm) | Gets all point codes of the corridor. |
|  | [GetReferenceInfo](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/e00188ee-9ed6-8663-c7f5-cbc64fdc2399.htm) | For Data Shortcut reference entity (IsReferenceObject == true), gets the entity's reference information.  (Inherited from [Entity](Entity.md)) |
|  | [GetShapeCodes](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/8371329e-5d13-8591-7e40-ba9db81b3b85.htm) | Gets all shape codes of the corridor. |
|  | [GetTargets](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/5dbf6007-6a43-52b3-d45c-b7227fb6786d.htm) | Gets the targets information. The returned object can be modified and passed to SetTargets() to update a corridor's subassembly targets information. |
|  | [Rebuild](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/117d76da-9e87-3947-368e-c3de897023f3.htm) | Forces the corridor to rebuild. |
|  | [SetTargets](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/5eba086f-2bea-d5c5-2d3d-e2f430277031.htm) | Sets the target information. The updatedTargets parameter is a SubassemblyTargetInfoCollection object that should be obtained from the GetTargets() method. |

## Remarks

A corridor in Civil 3D represents a path, such as a road, trail, railroad, or airport runway. The geometry of a
corridor is defined by a horizontal Alignment and a Profile. Together, these form the baseline - the centerline of
the 3D path of the Corridor.

Along the length of the baselines is a series of Assembly objects, which define the cross-sectional shape of the
Alignment. Common points in each Assembly are connected to form feature lines (
[FeatureLine](FeatureLine.md) objects).
Together the assemblies and feature lines form the 3D shape of a corridor.

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)

[AppliedAssembly class](AppliedAssembly.md)

[FeatureLine class](FeatureLine.md)
