The container object used to associate pipes and structures that are part of the same pipe run or pipe network.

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
                      Autodesk.Civil.DatabaseServicesPressurePipeNetwork\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccPressurePipesMgd (in AeccPressurePipesMgd.dll) Version: 13.8.0.1516

## Syntax

#### C#

```
public sealed class PressurePipeNetwork : GeoEntity
```

#### VB

```
Public NotInheritable Class PressurePipeNetwork
	Inherits GeoEntity
```

#### C++

```
public ref class PressurePipeNetwork sealed : public GeoEntity
```

The PressurePipeNetwork type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [Application](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/6c8eb140-7eee-7c6f-e283-52289fa12db1.htm) | Gets the Application. Not currently implemented.  (Inherited from [Entity](Entity.md)) |
|  | [AppurtenanceNameTemplate](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/5a9a9bde-8721-55a6-0689-fd1d5a39b9cd.htm) | Gets or sets the appurtenance name template string. |
|  | [AppurtenancePlanLabelStyleId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/31bdff41-c045-7508-3ee8-349a6430a835.htm) | Gets or sets the appurtenance plan label style id. |
|  | [AppurtenancePlanLabelStyleName](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/e7766ab2-680c-4fa2-051f-9a074bd689ec.htm) | Gets or sets the appurtenance plan label style name. |
|  | [AppurtenancePlanLayerId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/0b8411f6-2900-c3dc-6932-3eeeef23255e.htm) | Gets or sets the appurtenance plan layer id. |
|  | [AppurtenancePlanLayerName](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/63ffc0f1-39fc-ab78-2315-5a6331dd65a8.htm) | Gets or sets the appurtenance plan layer name. |
|  | [AppurtenanceProfileLabelStyleId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/625c499c-0ae0-11bd-b193-cc75abc1fca7.htm) | Gets or sets the appurtenance profile label style id. |
|  | [AppurtenanceProfileLabelStyleName](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/5bf93369-3695-42e3-a479-b15b9ca041e1.htm) | Gets or sets the appurtenance profile label style name. |
|  | [AppurtenanceProfileLayerId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/f5d9cdfc-4826-1b17-a052-86acbd60fb20.htm) | Gets or sets the appurtenance profile layer id. |
|  | [AppurtenanceProfileLayerName](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/69450b06-71bb-f900-0b9e-a3349eecf0aa.htm) | Gets or sets the appurtenance profile layer name. |
|  | [CrossingPressurePipeProfileLabelStyleId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/b8cef555-ace9-78a4-ff42-db3f3bfd62f8.htm) | Gets or sets the crossing pressure pipe profile label style id. |
|  | [CrossingPressurePipeProfileLabelStyleName](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/03921789-5965-fcd5-d3aa-3d34dd6b23a9.htm) | Gets or sets the crossing pressure pipe profile label style name. |
|  | [CurrentPartListId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/29d7d958-1e55-6fdf-5f2c-e63589f663d5.htm) | **Obsolete.**  Gets or sets the current part list id. |
|  | [Description](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/751d9a84-e54f-fe00-8ed3-fcd5e0a052f1.htm) | Gets or sets the Entity object's description.  (Inherited from [Entity](Entity.md)) |
|  | [DisplayName](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/2629052f-fc61-f600-baa0-f5bc5ba3e4c7.htm) | Gets the Entity object's display name.  (Inherited from [Entity](Entity.md)) |
|  | [Document](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/af463576-0cf6-322d-27b6-7eb56f9e669f.htm) | Gets the Document. Not currently implemented.  (Inherited from [Entity](Entity.md)) |
|  | [FingerPrint](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/ae0e32a3-5a2e-2e79-5ea4-0fb99e170476.htm) | Gets or sets FingerPrint of the Entity.  (Inherited from [Entity](Entity.md)) |
|  | [FittingNameTemplate](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/e563b1e0-849f-eef9-c9f5-872ea9a5dbc5.htm) | Gets or sets the fitting name template string. |
|  | [FittingPlanLabelStyleId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/ab5aeb98-f1bd-80cb-de6c-9ce6fce9b1aa.htm) | Gets or sets the fitting plan label style id. |
|  | [FittingPlanLabelStyleName](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/173cd634-e9b9-acfb-8e3e-992fe8e143bd.htm) | Gets or sets the fitting plan label style name. |
|  | [FittingPlanLayerId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/cd8049a3-357e-8a13-f8c8-9709dca8df79.htm) | Gets or sets the fitting plan layer id. |
|  | [FittingPlanLayerName](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/6ff82ecd-23e8-13a1-9dfe-5b38f977bc27.htm) | Gets or sets the fitting plan layer name. |
|  | [FittingProfileLabelStyleId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/f98eac1e-cc44-4ae2-1e50-0683937473ba.htm) | Gets or sets the fitting profile label style id. |
|  | [FittingProfileLabelStyleName](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/ce1cd450-d808-6227-0f00-68284147e8e9.htm) | Gets or sets the fitting profile label style name. |
|  | [FittingProfileLayerId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/c1037211-d968-154d-fb01-47d53e385076.htm) | Gets or sets the fitting profile layer id. |
|  | [FittingProfileLayerName](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/98137558-3656-42a6-eb02-ab9e0428a4f6.htm) | Gets or sets the fitting profile layer name. |
|  | [FolderId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/1b239e15-c3a2-eda5-2a3a-5c9c40d54078.htm) | Gets the folder ObjectId of the Entity Returns ObjectId::Null if the Entity is located in root folder  (Inherited from [Entity](Entity.md)) |
|  | [HasPipeRun](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/c1ac3f78-1aac-37b5-d93e-34c75b27d7da.htm) | Gets whether the pressure pipe network contains pipe run. |
|  | [IsCWSReferenceObject](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/baa311eb-b969-c6a7-36fb-35b50fec725e.htm) | Gets whether the Entity is a Civil Worksharing reference object. A Civil Worksharing reference object is a Civil object shared to Shared Space. It is not editable. But it can be updated to the new version in the Shared Space.  (Inherited from [Entity](Entity.md)) |
|  | [IsCWSSourceObject](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/a4314eed-319f-dcb5-71df-2c94f905762a.htm) | Gets whether the Entity is a Civil Worksharing source object. A Civil Worksharing source object is a Civil object shared to Shared Space. It is editable and can be updated to Shared Space.  (Inherited from [Entity](Entity.md)) |
|  | [IsEmpty](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/56071822-9e50-267a-1f45-13b95b7bd60c.htm) | Gets whether the pressure pipe network does not contain any part. |
|  | [IsPartialReferenceObject](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/230a34c2-321a-1d9e-410f-6b68cd8b9e00.htm) | Gets whether the surface is partial reference surface.  (Inherited from [Entity](Entity.md)) |
|  | [IsReadOnlyReferenceObject](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/1b13576f-032f-00cb-6608-e8d296d4aff2.htm) | Gets whether the Entity is a readonly reference object. A readonly reference object is either a data shortcut referece object or a Civil Worksharing reference object.  (Inherited from [Entity](Entity.md)) |
|  | [IsReferencedSourceExisting](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/fe81e385-4784-0d7e-5f43-62b35e998727.htm) | For reference object (IsReferenceObject == true), it will try to get its source entity while opening a drawing. This indicates whether the reference object has source entity.  (Inherited from [Entity](Entity.md)) |
|  | [IsReferenceObject](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/fe937bd1-a2fb-247f-77dd-bc9792126591.htm) | Gets whether the Entity is a reference object. A reference object is located in another drawing, and linked using a data shortcut or Vault. If the entity is native to the current drawing this property returns false; if it is being referenced via data shortcuts or AutoCAD Vault it returns true.  (Inherited from [Entity](Entity.md)) |
|  | [IsReferenceStale](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/68011554-3b75-81b6-8b4a-d44de36e91c2.htm) | For reference objects (IsReferenceObject == true), gets whether the Entity object's reference is stale.  (Inherited from [Entity](Entity.md)) |
|  | [IsReferenceSubObject](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/ec05972c-a5c2-60a0-4d73-e1e090481e43.htm) | For reference objects (IsReferenceObject == true), gets whether the Entity is a reference subobject. For example, when iterating through the structure of a pipe network referenced from another drawing, this property is true for each entity.  (Inherited from [Entity](Entity.md)) |
|  | [IsReferenceValid](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/14ccd879-453f-ac71-9ee7-9ea6aa76f24f.htm) | For reference objects (IsReferenceObject == true), gets whether the Entity object's reference is valid.  (Inherited from [Entity](Entity.md)) |
|  | [IsUsed](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/58470582-4e3c-e5af-7ca7-6e63c595c5e9.htm) | Gets whether the style is used by other objects in the current drawing.  (Inherited from [Entity](Entity.md)) |
|  | [MaximumElevation](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/eaeca582-b485-8200-8888-80345c5ab17d.htm) | Gets the maximum elevation value. |
|  | [MinimumElevation](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/ca8ea515-9a8f-c409-a5f9-320b4703ae41.htm) | Gets the minimum elevation value. |
|  | [ModifiedAppurtenancePlanLayerName](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/da5eb119-3336-327a-0d80-6b5c501a4586.htm) | Gets or sets the modified appurtenance plan layer name, with suffix or prefix (returns the same as AppurtenancePlanLayerName if there is no suffix or prefix) |
|  | [ModifiedAppurtenanceProfileLayerName](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/6f67520c-7e94-a47e-ddd2-5a6e4648fbdd.htm) | Gets or sets the modified appurtenance profile layer name, with suffix or prefix (returns the same as AppurtenanceProfileLayerName if there is no suffix or prefix) |
|  | [ModifiedFittingPlanLayerName](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/1346c45a-0b50-03e4-758d-442bc1a8f4b1.htm) | Gets or sets the modified fitting plan layer name, with suffix or prefix (returns the same as FittingPlanLayerName if there is no suffix or prefix) |
|  | [ModifiedFittingProfileLayerName](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/e1329f6c-d774-5999-4acf-e5a15561cbe3.htm) | Gets or sets the modified fitting profile layer name, with suffix or prefix (returns the same as FittingProfileLayerName if there is no suffix or prefix) |
|  | [ModifiedPipePlanLayerName](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/bce6d7be-0317-1c4b-cb8d-e42d592a5892.htm) | Gets or sets the modified pipe plan layer name, with suffix or prefix (returns the same as PipePlanLayerName if there is no suffix or prefix) |
|  | [ModifiedPipeProfileLayerName](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/73c73719-8e76-4f42-de4a-5ef0c8f107ab.htm) | Gets or sets the modified pipe profile layer name, with suffix or prefix (returns the same as PipeProfileLayerName if there is no suffix or prefix) |
|  | [ModifiedPipeSectionLayerName](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/94a92af6-11a1-b2b0-f817-29f6dc586362.htm) | Gets or sets the modified pipe section profile layer name, with suffix or prefix (returns the same as PipeSectionLayerName if there is no suffix or prefix) |
|  | [Name](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/124ec750-1b7b-7c09-e65d-5967901a0606.htm) | Gets or sets the Entity object's name.  (Inherited from [Entity](Entity.md)) |
|  | [PartsListId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/e92420ba-4fde-9abd-f128-b13ab311e60d.htm) | Gets or sets the current part list id. |
|  | [PartsListName](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/47cda71b-9cc2-a8cb-c37a-ccd2e21bf20a.htm) | Gets/Sets the PartsList by name. The name must be of an object of type PressurePartsList |
|  | [PipeNameTemplate](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/531fad85-7957-ff27-1842-cd6c95c0182e.htm) | Gets or sets the pipe name template string. |
|  | [PipePlanLabelStyleId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/b57dd16e-d61d-4c4a-16f2-70dc8931f59e.htm) | Gets or sets the pressure pipe plan label style id. |
|  | [PipePlanLabelStyleName](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/78fe5c65-a023-bb81-abb2-647d9b8e8f50.htm) | Gets or sets the pressure pipe plan label style name. |
|  | [PipePlanLayerId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/14c149c3-2e4d-83e8-c669-e81e7e9db900.htm) | Gets or sets the pipe plan layer id. |
|  | [PipePlanLayerName](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/11792a46-a484-6b73-eb4b-9dca534b6f9a.htm) | Gets or sets the pipe plan layer name. |
|  | [PipeProfileLabelStyleId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/c62637d9-97a6-e10c-0181-622343e25d18.htm) | Gets or sets the pressure pipe profile label style id. |
|  | [PipeProfileLabelStyleName](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/98fdbf26-435e-980e-0b3a-78ab35c6589b.htm) | Gets or sets the pressure pipe profile label style name. |
|  | [PipeProfileLayerId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/d10a381f-f117-9018-ba37-2c9b5da2ec75.htm) | Gets or sets the pipe profile layer id. |
|  | [PipeProfileLayerName](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/4dd9e993-8932-6fb3-f0d2-78e4a7e02cce.htm) | Gets or sets the pipe profile layer name. |
|  | [PipeRunNameTemplate](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/7dbd8ff4-e3dc-0241-7705-89c3974b1244.htm) | Gets or sets the pipe run name template string. |
|  | [PipeRuns](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/44843cf5-61f1-c4f7-ff19-dcab165e915f.htm) | Gets the PipeRun collection object for the PressurePipeNetwork. |
|  | [PipeSectionLabelStyleId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/d787a670-bba8-a777-728c-273e24edd358.htm) | **Obsolete.**  Gets or sets the pressure pipe section label style id. |
|  | [PipeSectionLabelStyleName](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/9029ea91-ca92-d6c6-5473-d42c5736c50c.htm) | **Obsolete.**  Gets or sets the pressure pipe section label style name. |
|  | [PipeSectionLayerId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/9d5fb7eb-f7c6-b058-871e-73469bb56c43.htm) | Gets or sets the pipe section layer id. |
|  | [PipeSectionLayerName](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/4ec2fd06-b31c-0448-3bca-c48806cf86a0.htm) | Gets or sets the pipe section layer name. |
|  | [ReferenceAlignmentId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/cd406402-ad86-5a8a-8559-5232a6e7ce5f.htm) | Gets or sets the reference alignment id. |
|  | [ReferenceAlignmentName](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/3bcf82cc-7bf5-f45f-d18e-8fbb85eef777.htm) | Gets or sets the reference alignment name. |
|  | [ReferenceSurfaceId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/5c2979d5-4db5-d4ea-99dd-62ad69bb03a3.htm) | Gets or sets the reference surface id. |
|  | [ReferenceSurfaceName](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/596f9dc4-8e7a-5917-71bf-0aa0a0ad806c.htm) | Gets or sets the reference surface name. |
|  | [ShowToolTip](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/c92ebb30-3209-0eb4-00f6-5fe43986f900.htm) | Gets or sets whether to show tooltips for the Entity.  (Inherited from [Entity](Entity.md)) |
|  | [StyleId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/8ca3cbb7-8f41-cfb4-e030-d60289478846.htm) | Gets or sets the Entity object's style Id.  (Inherited from [Entity](Entity.md)) |
|  | [StyleName](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/1b642b40-2d4b-1d6b-ed7d-97cd645ade91.htm) | Gets or sets the Entity object's style name.  (Inherited from [Entity](Entity.md)) |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [AddAppurtenance(ObjectId)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/bf0f86e9-24f6-5920-ce9b-a0e7456631c3.htm) | Creates and adds a new fitting into the network. |
|  | [AddAppurtenance(Point3d, PressurePartSize)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/33e97c11-7476-a9cf-768a-ae26f6d06aa9.htm) | Creates and adds a new appurtenance into the network. |
|  | [AddCurvePipe(PipeCurveGeometry, PressurePartSize)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/0e8aab8f-a166-d241-e2bd-e0615c6ae153.htm) | Adds a curve pipe by using the geometry information. |
|  | [AddCurvePipe(Point3d, Point3d, Point3d, PressurePartSize)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/09724962-1d70-9ae6-7632-07cb6f8ef953.htm) | **Obsolete.**  Adds a curve pipe by using the geometry information. |
|  | [AddCurvePipe(Point3d, Vector2d, Point3d, PressurePartSize)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/9d71a7bb-924d-699d-455b-fbd7827e2bbe.htm) | **Obsolete.**  Adds a curve pipe by using the geometry information. |
|  | [AddFitting(ObjectId)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/dff951c7-81af-fbaa-035a-5bc71f0a4d88.htm) | Adds an existing fitting into the network. |
|  | [AddFitting(Point3d, PressurePartSize)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/6b484b64-d57c-e6f6-f050-1e44362116a3.htm) | Creates and adds a new fitting into the network. |
|  | [AddLinePipe](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/59ffaa97-7ebd-c451-f5ef-3cbaaf19ce30.htm) | Adds a line pipe by using the geometry information of an input line. |
|  | [AddPipe](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/dcae9f40-47a5-c5c8-b2b1-7e5b37e376c0.htm) | Adds an existing pressure pipe into the network. |
|  | [ComputeFingerPrint](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/cb83fa6b-3ad5-fb58-59d8-b6d75ecc0da9.htm) | Compute FingerPrint of the Entity.  (Inherited from [Entity](Entity.md)) |
|  | [Create](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/0dd0ecc7-2767-c8cf-105b-04fd38bfe708.htm) | Creates a pressure pipe network specified by name. |
|  | [GetAppurtenanceIds](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/942514be-c0fe-9acf-3543-b416e0ad57cb.htm) | Gets the objectId collection of all appurtenances belonging to this network. |
|  | [GetFittingIds](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/89628ecf-0961-b024-84c1-b63bca46d7fc.htm) | Gets the objectId collection of all fittings belonging to this network. |
|  | [GetPipeIds](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/e1d2816a-1d5f-c12f-9afd-9d3206c44253.htm) | Gets the objectId collection of all pipes belonging to this network. |
|  | [GetReferenceInfo](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/e00188ee-9ed6-8663-c7f5-cbc64fdc2399.htm) | For Data Shortcut reference entity (IsReferenceObject == true), gets the entity's reference information.  (Inherited from [Entity](Entity.md)) |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
